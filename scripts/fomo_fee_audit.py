#!/usr/bin/env python3
"""Fomo spot fee auditor for referral code CODE10.

Computes no-code vs CODE10 spot fees per Help Center #14436214 (fee bands)
and #15171268 (10% discount, 0.50% -> 0.45%, code until first trade,
referrer earns 25% of referred fees). Also runs the $200 three-outcome
fee-line check and audits the 116-code registry CSV.

Usage:
    python3 scripts/fomo_fee_audit.py 250
    python3 scripts/fomo_fee_audit.py 250 --chain base --json
    python3 scripts/fomo_fee_audit.py --check-200
    python3 scripts/fomo_fee_audit.py --audit-registry data/fomo-referral-codes-2026.csv
"""
import argparse
import csv
import json
import sys

SOLANA_STD_PCT = 0.0050
REF_DISCOUNT = 0.10
EVM_CHAINS = {"base", "bnb", "monad", "ethereum", "robinhood", "arc", "elysium"}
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


def check_200() -> dict:
    """The $200 fee-line check: three honest outcomes on a Solana trade."""
    return {
        "order_usd": 200,
        "chain": "solana",
        "no_code_usd": 1.00,
        "code10_percentage_rate_usd": 0.90,
        "code10_fixed_floor_usd": 0.95,
        "zone_note": (
            "190 to 211 USDC is unanswered by the Help Center: "
            "0.95 / 0.0045 = 211.11, so the floor and the percentage rate "
            "cross at about $211. Either $0.90 or $0.95 proves the code "
            "is active; $1.00 proves it is not."
        ),
        "unambiguous_check": {"order_usd": 250, "no_code_usd": 1.25, "code10_usd": 1.13},
    }


def audit_registry(path: str) -> dict:
    """Audit the 116-code registry CSV: counts, CODE10 present, cashback flags."""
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
    if len(rows) != 116:
        problems.append("expected 116 codes, found %d" % len(rows))
    return {
        "file": path,
        "total_codes": len(rows),
        "groups": groups,
        "code10_present": "CODE10" in codes,
        "cashback_claims": cashback,
        "problems": problems,
        "status": "OK" if not problems else "CHECK FAILED",
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fomo Spot Fee Auditor (referral code CODE10)"
    )
    parser.add_argument("order_usd", type=float, nargs="?", default=250.0,
                        help="Single swap order size in USDC/USD")
    parser.add_argument("--chain", default="solana",
                        help="Target chain: solana, base, bnb, monad, ethereum, robinhood, arc, elysium")
    parser.add_argument("--no-code", action="store_true",
                        help="Quote without a referral code")
    parser.add_argument("--check-200", action="store_true",
                        help="Print the $200 three-outcome fee-line check")
    parser.add_argument("--audit-registry", metavar="CSV",
                        help="Audit a referral code registry CSV")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    if args.check_200:
        out = check_200()
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Fomo $200 Fee-Line Check | Solana lowest-fee route")
        print("No code: $%.2f" % out["no_code_usd"])
        print("CODE10 + percentage rate: $%.2f" % out["code10_percentage_rate_usd"])
        print("CODE10 + fixed floor: $%.2f" % out["code10_fixed_floor_usd"])
        print(out["zone_note"])
        u = out["unambiguous_check"]
        print("Unambiguous check: $%d trade -> $%.2f no code, $%.2f with CODE10"
              % (u["order_usd"], u["no_code_usd"], u["code10_usd"]))
        return

    if args.audit_registry:
        out = audit_registry(args.audit_registry)
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Registry audit: %s" % out["file"])
        print("Total codes: %d (expected 116)" % out["total_codes"])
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
