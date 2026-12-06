# Changelog - fomoreferralcode/fomoreferralcode

## 6 December 2026 - B2-1 (vs Pump.fun app, is-fomo-legit, referral code not working)

- Three new hub pages, one push: `/fomo-vs-pump-fun-app/` (~1,925 words), `/is-fomo-legit/` (~1,986 words), `/fomo-referral-code-not-working/` (~1,478 words). All three open with a table, not the generic steps card, and each carries one contextual link to a sibling repo (vs to the app trade guide, legit to the app download guide, not-working to the app how-to-use guide).
- Vs Pump.fun app is honest about losing the platform-fee column: Pump.fun app 0.45% to 0.40% with a code beats Fomo 0.50% to 0.45% with CODE10 at every size in the $25/$100/$250/$1,000 table. Fomo wins on major tokens (0.05%), 8 chains on one balance, and zero Solana gas. Pump.fun figures are labelled reported, not from a Pump.fun fee page: no public Pump.fun fee schedule could be cited on 6 December 2026. The $50 deposit match is stated with its conditions (first in-app fiat purchase, trades on 5 separate days within 10 days, paid in instalments).
- Is Fomo legit answers the brokerlistings "We don't recommend making a deposit" verdict and the wealthreviewreport 1.0/5 score with funding ($2M pre-seed Feb 2025, $17M Series A Benchmark 6 Nov 2025, $75M Series B Index Ventures 22 Jun 2026, $94M total; $550M valuation reported by Fortune, not announced by the company), store ratings (App Store 4.8 from about 29,000 ratings, version 1.108.4; Google Play 4.6, 1M+ downloads, updated 30 Nov 2026), Privy self-custody (sharded keys, no seed phrase, exportable, export not guaranteed by the terms), and the verified scam-domain list (fomo.gd, web-fomo.com, claim-fomo.family, fomoo.family, fomoappfamily.com). Written from the hub angle (registry, fee, code), not a copy of the referralcode.site page.
- Referral code not working is a situation table from Help Center 15171268 (updated 10 November 2026, fetched 6 December 2026): deposit is not a trade, so the window stays open; first trade closes it; a recorded referrer cannot be changed; an X Solana token-link signup records a referrer at signup; a different login is a different account; an old username kills the old code; a $0.95 fee on a $100 trade can be correct. Support path (Portfolio, gear, Help and Support, Contact support) quoted from the article.
- All three pages: 9-node JSON-LD graph, meta descriptions 153-155 characters, titles 49-50 characters, 1 H1, no skipped headings, dateModified set to the real edit time. Sitemap, llms.txt, feed, README, and CHANGELOG updated. Hub index links the three new pages; how-to-enter and which-code link the not-working page.
- Verification: 0 em dashes, 0 emoji, 0 banned phrases in staging; `scripts/fomo_fee_audit.py --check-fees` PASS; fee-table numbers cross-checked against the audit CLI; D2-7 copywriting pattern scan clean on all three drafts.

## 6 December 2026 - D2 trust + consistency (calculator zone, copy error, footer touch, unsourced claims, check-fees, ghost promises)

- Calculator now shows both honest outcomes in the $190-$211 zone ($190: $0.86 or $0.95; $200: $0.90 or $0.95) with the zone note from the CLI, and hides the note on error. Empty state now says why it is empty: "No trade size entered yet. Enter a trade size above 0."
- Copy failure is no longer silent: when clipboard.writeText and the execCommand fallback both fail, the code card shows "Copy failed, long-press the code" (all 5 pages).
- Footer links now have 0.625rem vertical padding (about 40px touch target). Nav blur keeps a one-line purpose comment in styles.css.
- Code-card dialect unified to the family style: struck-through 0.50% and bold 0.45% (all 5 pages).
- Removed the unsourced "There is no lengthy verification at sign-up." claim from the how-to-enter page; the Apple ID / Google sign-in fact stays.
- scripts/fomo_fee_audit.py gains --check-fees, ported from the app checker: it validates every fee-table row in index.html, fomo-trading-fees, and README.md against the fee bands (17 rows, PASS; fails on a deliberately wrong $250 row).

## 6 December 2026 - Fase A (audit fixes: $190 two outcomes, code entry, registry, CLI)

- $190 now shows two honest outcomes everywhere: hub index table $0.95 or $0.86 (saved $0.00 or $0.09), fees page tier row kept with a boundary note, README prosa rewritten to the two-outcome wording. The "starts to matter at $190" prosa is gone from the index and the README.
- Fee-band boundary fixed to "$5 to under $47.50" in the index, the how-to-enter page, the fees page (table and JSON-LD/FAQ), and the which-code page, matching the CSV bands 5 to 47.49 / 47.50 to 189.99.
- Code-entry narrative aligned to Help Center 15171268 in the how-to-enter page (steps, web vs mobile, JSON-LD, FAQ), the hub index steps, and the quick-answers JSON: the mobile app asks at login, paste CODE10 there; a code from the web invite link applies on its own after login; a code only until the first trade; support path for 0 trades and no referrer; a recorded referrer cannot be removed or changed.
- After-signup page: removed "quoted word for word" and "word for word" (the decision table is a paraphrase, not a quote). The verbatim quote stays as it is.
- Which-code page: added Fomo Terms, Section 8.3 to Sources for the cashback claim.
- Fee schedule CSV: $250 referrer share corrected 0.2825 to 0.28125 USDC; added two $190 fee-line-check rows (percentage rate $0.86, fixed floor $0.95).
- Registry: zeeaio source returns 410 Gone; verdict now says so honestly (checked 6 Dec 2026), row kept, no replacement source invented. Trenchfees and fomoappreferral sources confirmed live via search index; their rows unchanged.
- Fee audit CLI: orders from 190 to 211 USDC on Solana now print a note that the zone is unanswered by the Help Center (floor $0.95 vs percentage rate); numbers unchanged.
- SEO hygiene: hub index og:description trimmed from 165 to 156 characters; llms.txt page link texts now match the page titles exactly; og:locale en_US and og:updated_time added to all 4 spokes (and og:locale to the index); Help Center slug supported-blockchains updated to supported-chains in HTML, llms.txt, README, and quick-answers JSON; README now links LICENSE-CODE.

## 6 December 2026 - Hub fix round 1 (README, LICENSE, sibling links, hygiene)

- README rewritten from the 89-line Wave-1 version: fee table with the $190 to $211 zone, "What this hub is not", related sites and repos (including both sibling repos), linked open data, verify and contribute steps, file map with CHANGELOG, LICENSE, and the GSC verification file. 0 em dashes.
- LICENSE added: CC BY 4.0 full text for site content and open data. LICENSE-CODE added: MIT for code (Python CLI, stylesheets). The README license claims now have the files behind them.
- Hub index now links to both sibling repos (Fomo Family guide, Fomo App guide), to the Hugging Face is-fomo-legit dataset (HF #34), and to the full podcast episode list (episodes 1, 2, 4, 5, 6, 7) plus the podcast RSS feed.
- Sibling links added to spokes: fees page to the Fomo app trade guide, the gas-fees dataset (HF #35), and the Perplexity fees session (P23); which-code page to the Fomo Family referral program; after-signup page to how to join Fomo Family.
- Hygiene: meta descriptions on all 5 pages trimmed below 160 characters; hub index JOIN2026 row updated (first round stayed unpaid, payouts rescheduled to January 2027); feed title for the how-to-enter page now matches the page title; sitemap now lists 5 pages only (the 2 CSV entries removed, matching the Wave-1 plan and the two sibling repos); 11 em dashes removed from llms.txt; fee audit CLI output fixed (the duplicated "With CODE10" segment in the Standard Fee line).

## 6 December 2026 - Wave-1 (first push)

- Hub `/` (Fomo Referral Code CODE10: 10% Off Spot Fees) + 4 spokes: `/how-to-enter-fomo-referral-code/`, `/can-i-add-fomo-referral-code-after-signup/`, `/which-fomo-referral-code-gives-the-most/`, `/fomo-trading-fees/`.
- Open data: fee schedule CSV, 116-code referral code registry CSV (checked 1 December 2026), quick answers JSON, and the `scripts/fomo_fee_audit.py` fee audit CLI.
- Meta: robots.txt, sitemap.xml (7 URLs, lastmod 2026-12-06), llms.txt, feed.xml (5 items), 404.html.
- All facts checked 6 December 2026 against Fomo Help Center articles 15171268, 14436214, 14436558, and 15453645.
