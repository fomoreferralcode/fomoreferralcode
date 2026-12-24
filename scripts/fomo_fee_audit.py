#!/usr/bin/env python3
"""Fomo spot fee auditor for referral code CODE10.

Computes no-code vs CODE10 spot fees per Help Center #14436214 (fee bands)
and #15171268 (10% discount, 0.50% -> 0.45%, code until first trade,
referrer earns 25% of referred fees). Also runs the $250 decisive fee-line check
($1.13 with CODE10, $1.25 without it; $190-$211 overlap zone) and audits the 117-code registry CSV.

Usage:
    python3 scripts/fomo_fee_audit.py 250
    python3 scripts/fomo_fee_audit.py 250 --chain base --json
    python3 scripts/fomo_fee_audit.py --check-250
    python3 scripts/fomo_fee_audit.py --audit-registry data/fomo-referral-codes-2026.csv
    python3 scripts/fomo_fee_audit.py --check-fees
"""
import argparse
import csv
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOLANA_STD_PCT = 0.0050
REF_DISCOUNT = 0.10
EVM_CHAINS = {"base", "bnb", "monad", "ethereum", "robinhood", "arc", "elysium", "ink"}  # eight EVM chains; plus Solana, nine supported
BASE_URL = "https://fomoreferralcode.github.io/fomoreferralcode/"


def quote_spot_fee(order_usd: float, chain: str = "solana", has_code: bool = True) -> dict:
    """Compute standard vs CODE10 spot fees per HC #14436214 and #15171268."""
    if order_usd <= 0:
        raise ValueError("Order size in USD/USDC must be positive.")
    c = chain.lower().strip()
    if c == "solana":
        if order_usd < 5.0:
            std = 0.10
            disc = 0.10
            band = "under 5 USDC fixed floor (unchanged by referral code)"
        elif order_usd < 47.50:
            std = order_usd * 0.02
            disc = std
            band = "5 to 47.49 USDC 2.00% band (unchanged by referral code)"
        elif order_usd < 190.0:
            std = 0.95
            disc = 0.95
            band = "47.50 to 189.99 USDC fixed 0.95 floor (unchanged by referral code)"
        else:
            std = order_usd * SOLANA_STD_PCT
            disc = std * (1.0 - REF_DISCOUNT)
            band = "190 USDC and above percentage tier (0.50% -> 0.45% with CODE10)"
        gas_note = "Solana gas, priority fees, and token rent covered by Fomo"
    elif c in EVM_CHAINS or c == "evm":
        std = order_usd * SOLANA_STD_PCT
        disc = std * (1.0 - REF_DISCOUNT)
        band = "EVM percentage spot tier (0.50% -> 0.45% with CODE10)"
        gas_note = "User-paid network gas shown on the execution quote"
    else:
        raise ValueError(
            "Unsupported network '%s'. Choose solana, evm, or %s."
            % (chain, ", ".join(sorted(EVM_CHAINS)))
        )

    fee_paid = disc if has_code else std
    return {
        "chain": c,
        "order_usd": round(order_usd, 2),
        "band": band,
        "standard_fee_usd": round(std, 4),
        "discounted_fee_usd": round(disc, 4),
        "applied_fee_usd": round(fee_paid, 4),
        "saved_usd": round(std - disc, 4),
        "referrer_25pct_usd": round(fee_paid * 0.25, 4),
        "gas_policy": gas_note,
    }


def check_250() -> dict:
    """The $250 decisive fee-line check, with the $200 overlap outcomes."""
    return {
        "order_usd": 200,
        "chain": "solana",
        "no_code_usd": 1.00,
        "code10_percentage_rate_usd": 0.90,
        "code10_fixed_floor_usd": 0.95,
        "zone_note": (
            "190 to 211 USDC is unanswered by the Help Center: "
            "0.95 / 0.0045 = 211.11, so the floor and the percentage rate "
            "cross at about $211. A $200 preview is not decisive "
            "by itself; use $250: $1.13 with CODE10, $1.25 without it."
        ),
        "decisive_check": {"order_usd": 250, "no_code_usd": 1.25, "code10_usd": 1.13},
    }


def audit_registry(path: str) -> dict:
    """Audit the 117-code registry CSV: counts, CODE10 present, cashback flags."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    codes = [r["code"] for r in rows]
    groups = {}
    for r in rows:
        groups[r.get("group", "unknown")] = groups.get(r.get("group", "unknown"), 0) + 1
    cashback = [r["code"] for r in rows if "cashback" in (r.get("claim_en", "") or "").lower()]
    problems = []
    if "CODE10" not in codes:
        problems.append("CODE10 missing from registry")
    if len(codes) != len(set(codes)):
        problems.append("duplicate codes in registry")
    if len(rows) != 117:
        problems.append("expected 117 codes, found %d" % len(rows))
    return {
        "file": path,
        "total_codes": len(rows),
        "groups": groups,
        "code10_present": "CODE10" in codes,
        "cashback_claims": cashback,
        "problems": problems,
        "status": "OK" if not problems else "CHECK FAILED",
    }


def _expected_fees(amount):
    """(no-code fee, with-CODE10 fee) for a Solana lowest-fee-route trade.

    Returns None for the with-code fee inside the $190-$211 zone, where the
    Help Center gives two answers (the $0.95 floor or the percentage rate).
    """
    amt = Decimal(str(amount))
    if amt < 5:
        return (Decimal("0.10"), Decimal("0.10"))
    if amt < Decimal("47.50"):
        v = (amt * Decimal("0.02")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return (v, v)
    if amt < 190:
        return (Decimal("0.95"), Decimal("0.95"))
    std = (amt * Decimal("0.005")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if amt <= 211:
        return (std, None)
    code = (amt * Decimal("0.0045")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return (std, code)


def _parse_fee_cells(cells):
    """Fee-cell text ('$0.90 or $0.95', '0.10') -> list of Decimals."""
    return [Decimal(x) for x in re.findall(r"([\d.]+)", " ".join(cells))]


def cmd_check_fees(_args):
    """Every fee-table row in index.html, fomo-trading-fees, and README.md
    matches the fee bands; the $190-$211 zone must list both outcomes
    ($0.95 floor or percentage rate)."""
    ok = True
    total = 0
    html_re = re.compile(
        r'<tr><td>\$([\d,]+)</td><td class="num">([^<]*)</td><td class="num">([^<]*)</td>')
    check_re = re.compile(
        r'<tr><td>\$([\d,]+) Solana trade</td><td class="num">([^<]*)</td><td class="num">([^<]*)</td>')
    md_re = re.compile(
        r'^\| \$([\d,]+) \| \$([^|]*) \| \$([^|]*) \|', re.M)
    sources = [
        (ROOT / "index.html", html_re),
        (ROOT / "fomo-trading-fees" / "index.html", check_re),
        (ROOT / "README.md", md_re),
    ]
    for path, pattern in sources:
        rel = path.relative_to(ROOT)
        rows = pattern.findall(path.read_text())
        if not rows:
            print("FAIL: %s: no fee-table rows found" % rel)
            ok = False
            continue
        for size_s, no_s, code_s in rows:
            total += 1
            amount = Decimal(size_s.replace(",", ""))
            exp_no, exp_code = _expected_fees(amount)
            got_no = _parse_fee_cells([no_s])
            got_code = _parse_fee_cells([code_s])
            label = "%s $%s" % (rel, format(amount, "g"))
            if got_no != [exp_no]:
                print("FAIL: %s: no-code fee is %s, expect $%.2f" % (label, got_no, exp_no))
                ok = False
                continue
            if exp_code is None:
                # $190-$211 zone: the cell must list both honest outcomes,
                # the $0.95 floor and the percentage rate.
                rate = (amount * Decimal("0.0045")).quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP)
                if set(got_code) != {Decimal("0.95"), rate}:
                    print("FAIL: %s: with-CODE10 fee is %s, expect both "
                          "$0.95 floor and $%.2f rate in the $190-$211 zone"
                          % (label, got_code, rate))
                    ok = False
                    continue
                print("OK   %s: no-code $%.2f, CODE10 both zone outcomes" % (label, exp_no))
            elif got_code != [exp_code]:
                print("FAIL: %s: with-CODE10 fee is %s, expect $%.2f" % (label, got_code, exp_code))
                ok = False
                continue
            else:
                print("OK   %s: no-code $%.2f, CODE10 $%.2f" % (label, exp_no, exp_code))
    print("check-fees: %d rows, %s" % (total, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fomo Spot Fee Auditor (referral code CODE10)"
    )
    parser.add_argument("order_usd", type=float, nargs="?", default=250.0,
                        help="Single swap order size in USDC/USD")
    parser.add_argument("--chain", default="solana",
                        help="Target chain: solana, base, bnb, monad, ethereum, robinhood, arc, elysium, ink")
    parser.add_argument("--no-code", action="store_true",
                        help="Quote without a referral code")
    parser.add_argument("--check-250", "--check-200", dest="check_250", action="store_true",
                        help="Print the $250 decisive fee-line check ($200 overlap zone included)")
    parser.add_argument("--audit-registry", metavar="CSV",
                        help="Audit a referral code registry CSV")
    parser.add_argument("--check-fees", action="store_true",
                        help="Validate every fee-table row in index.html, "
                        "fomo-trading-fees, and README.md against the fee bands")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    if args.check_fees:
        sys.exit(0 if cmd_check_fees([]) == 0 else 1)

    if args.check_250:
        out = check_250()
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Fomo $250 Decisive Fee-Line Check | Solana lowest-fee route")
        print("Decisive check: $250 trade -> $1.13 with CODE10, $1.25 without it")
        print("$200 overlap-zone outcomes (not decisive by itself):")
        print("No code: $%.2f" % out["no_code_usd"])
        print("CODE10 + percentage rate: $%.2f" % out["code10_percentage_rate_usd"])
        print("CODE10 + fixed floor: $%.2f" % out["code10_fixed_floor_usd"])
        print(out["zone_note"])
        u = out["decisive_check"]
        print("Decisive check: $%d trade -> $%.2f no code, $%.2f with CODE10"
              % (u["order_usd"], u["no_code_usd"], u["code10_usd"]))
        return

    if args.audit_registry:
        out = audit_registry(args.audit_registry)
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Registry audit: %s" % out["file"])
        print("Total codes: %d (expected 117)" % out["total_codes"])
        print("Groups: %s" % json.dumps(out["groups"]))
        print("CODE10 present: %s" % out["code10_present"])
        print("Cashback claims: %s" % ", ".join(out["cashback_claims"]))
        print("Status: %s" % out["status"])
        if out["problems"]:
            for p in out["problems"]:
                print("Problem: %s" % p)
            sys.exit(1)
        return

    q = quote_spot_fee(args.order_usd, args.chain, not args.no_code)
    zone_note = None
    if (not args.no_code and q["chain"] == "solana"
            and 190.0 <= args.order_usd <= 211.0):
        zone_note = (
            "Note: 190 to 211 USDC is unanswered by the Help Center: "
            "0.95 / 0.0045 = 211.11, so the floor and the percentage rate "
            "cross at about $211. The fee above assumes the percentage rate; "
            "the $0.95 floor is the other honest outcome."
        )
    if args.json:
        if zone_note:
            q["zone_note"] = zone_note
        print(json.dumps(q, indent=2))
        return
    label = "With CODE10" if not args.no_code else "No code"
    print("Fomo Spot Quote | Chain=%s | Order=$%.2f | %s" % (q["chain"], q["order_usd"], q["band"]))
    print("Standard Fee: $%.4f -> %s: $%.4f (saved $%.4f)"
          % (q["standard_fee_usd"], label, q["applied_fee_usd"], q["saved_usd"]))
    if zone_note:
        print(zone_note)
    print("Referrer earns 25%% of the paid fee: $%.4f" % q["referrer_25pct_usd"])
    print("Gas Policy: %s" % q["gas_policy"])


if __name__ == "__main__":
    main()
