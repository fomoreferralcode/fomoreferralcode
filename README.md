# Fomo Referral Code CODE10 Hub

[![Checked 6 December 2026](https://img.shields.io/badge/Checked-6%20December%202026-emerald.svg)](https://github.com/fomoreferralcode/fomoreferralcode/blob/main/CHANGELOG.md)
[![Code CODE10](https://img.shields.io/badge/Code-CODE10-10b981.svg)](https://fomo.family/r/CODE10)
[![Spot fee 0.50% to 0.45%](https://img.shields.io/badge/Spot%20fee-0.50%25%20to%200.45%25-10b981.svg)](https://fomoreferralcode.github.io/fomoreferralcode/fomo-trading-fees/)
[![Open Data](https://img.shields.io/badge/Open%20Data-CSV%20%2B%20JSON-blue.svg)](https://fomoreferralcode.github.io/fomoreferralcode/data/fomo-referral-codes-2026.csv)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://github.com/fomoreferralcode/fomoreferralcode/blob/main/LICENSE)

**Fomo referral code CODE10 cuts spot trading fees by 10%, from 0.50% to 0.45% per trade, when applied before the first trade. This repo is the open hub for that code: the fee table, the 117-code registry, and a Python CLI that checks the numbers.**

Live site: https://fomoreferralcode.github.io/fomoreferralcode/

Join with CODE10: https://fomo.family/r/CODE10

Fee facts checked 6 December 2026 against Fomo Help Center articles 15171268, 14436214, 14436558, and 15453645; the code registry below was checked 1 to 8 December 2026. The nine-chain list, including Ink, was checked 24 December 2026 against Help Center articles 14436558, 14434419, and 14436214, updated 23 December 2026. This README was last updated on 25 December 2026.

Disclosure: the owner of CODE10 earns 25% of the spot trading fees paid by referred users, paid by Fomo out of that fee, not added on top. Perps referral trades count only after the referrer holds USDC in their own perps account (earlier perps trades do not count, and perps rewards are separate from the cash balance); Fomo has not published the perps reward rate, so 25% is the spot rate only. An invitee discount on perps fees is not documented. Independent guide, not affiliated with FOMO Labs, Inc. Trading can lose money; this is not financial advice.

## Contents

- [Quick answers](#quick-answers)
- [The fee check](#the-fee-check)
- [Pages](#pages)
- [Related sites and repos](#related-sites-and-repos)
- [What this hub is not](#what-this-hub-is-not)
- [Open data](#open-data)
- [Fee audit CLI](#fee-audit-cli)
- [How to verify and contribute](#how-to-verify-and-contribute)
- [File map](#file-map)
- [Sources](#sources)
- [Changelog](#changelog)
- [Disclaimer](#disclaimer)
- [License](#license)

## Quick answers

- **Verified code:** CODE10. 10% off Fomo spot fees, from 0.50% to 0.45% per trade. Apply at https://fomo.family/r/CODE10
- **How to enter:** Paste the code on the "Enter referral code" screen before tapping "Finish setup", before the first trade.
- **Can I add a code after sign-up?** Yes, but only before the first trade and only if no referrer is recorded yet. Ask in-app support (Portfolio, gear icon, Help and Support, Contact support). After the first trade, the referrer is locked and cannot be changed.
- **Which code gives the most?** Every valid code gives the same 10%. GET100 (100%) and TRADINGFEE (50%) are false. Fomo pays no cashback itself (Terms 8.3). DEAL 17.5% and JOIN2026 15% are promises by the code owners, paid by them if paid at all, outside the app.
- **What does the referrer earn?** 25% of the spot fee the referred trader pays, paid by Fomo out of its own fee, not added to the trade. Perps referral trades count only after the referrer holds USDC in their own perps account (earlier perps trades do not count, and perps rewards are separate from the cash balance), at a rate Fomo has not published; 25% is the spot rate only. On a $250 trade with CODE10 the fee is $1.13 and the referrer share is $0.28.
- **Supported chains:** Nine chains on one cash balance, no bridging or chain switching: Solana, Base, BNB Chain, Monad, Ethereum, Robinhood Chain, Arc, Elysium, and Ink. Ink is EVM, same EVM address, app from 1.113.0, USDC deposits on Ink, 0.50% plus network fee, explorer explorer.inkonchain.com.
- **Gas and perps:** Gas, priority fees, and first SPL token rent are covered on Solana only. Perps taker fees are about 0.095% per leg, about $1.90 per $1,000 round trip. No referral discount on perps has been verified for the person who signs up.

## The fee check

Solana lowest-fee route. The 10% discount only moves the percentage rate, so it changes nothing below $190. At exactly $190 the Help Center gives two answers, the $0.95 floor and the 0.50% rate, so with CODE10 the fee is $0.95 or $0.86.

| Trade size | No code | With CODE10 |
|---|---:|---:|
| $5 | $0.10 | $0.10 |
| $25 | $0.50 | $0.50 |
| $75 | $0.95 | $0.95 |
| $190 | $0.95 | $0.95 or $0.86 |
| $200 | $1.00 | $0.90 or $0.95 |
| $250 | $1.25 | $1.13 |
| $1,000 | $5.00 | $4.50 |

The $190 to $211 zone has two honest outcomes. The Help Center does not say whether the percentage rate or the $0.95 floor applies there (0.95 / 0.0045 = 211.11). At $200, the preview sits in the overlap zone and is not decisive by itself. Use $250: $1.13 with CODE10, $1.25 without it. Run `python3 scripts/fomo_fee_audit.py --check-250` to see the same check.

## Pages

| Page | What it answers |
|---|---|
| [Fomo Referral Code CODE10: 10% Off Spot Fees (0.50% to 0.45%)](https://fomoreferralcode.github.io/fomoreferralcode/) | The code, the fee check, the debunk table, the registry |
| [How to Enter a Fomo Referral Code: 6 Steps (CODE10)](https://fomoreferralcode.github.io/fomoreferralcode/how-to-enter-fomo-referral-code/) | Six steps in the right order, plus the mistakes that lose the discount |
| [Can I Add a Fomo Referral Code After Sign-Up? The 0-Trade Window](https://fomoreferralcode.github.io/fomoreferralcode/can-i-add-fomo-referral-code-after-signup/) | The 0-trade window, the support path, the X cashtag lock |
| [Which Fomo Referral Code Gives the Most? All Valid Codes Give 10%](https://fomoreferralcode.github.io/fomoreferralcode/which-fomo-referral-code-gives-the-most/) | Every valid code gives 10%, with the false claims named |
| [Fomo Trading Fees: The Honest Table (CODE10: 0.50% to 0.45%)](https://fomoreferralcode.github.io/fomoreferralcode/fomo-trading-fees/) | The full fee table by chain and trade size |
| [Fomo vs Pump.fun App: Fees, $50 Bonus, and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/fomo-vs-pump-fun-app/) | Honest vs page: Pump.fun is cheaper per trade, Fomo wins on majors, chains, gas |
| [Is Fomo Legit? Evidence, Funding, and Scam Domains](https://fomoreferralcode.github.io/fomoreferralcode/is-fomo-legit/) | Answers the negative reviews with funding, stores, custody, scam domains |
| [Fomo Referral Code Not Working? 8 Cases and Fixes](https://fomoreferralcode.github.io/fomoreferralcode/fomo-referral-code-not-working/) | Situation table from the 10 November 2026 rule; deposit is not a trade |
| [Fomo Gas Fees by Chain: Solana $0 vs Ethereum and Base](https://fomoreferralcode.github.io/fomoreferralcode/fomo-gas-fees-by-chain/) | Per-chain gas table for nine chains: Solana $0 covered, other eight chains 0.50% plus network fee, Ethereum highest |
| [Is Fomo Available in Your Country? 18+ and Blocked List](https://fomoreferralcode.github.io/fomoreferralcode/is-fomo-available-in-your-country/) | Three checks: 13 blocked places, perps and token limits, payment methods |
| [How Much Should Your First Fomo Trade Be? $112, $190, $211](https://fomoreferralcode.github.io/fomoreferralcode/how-much-should-your-first-fomo-trade-be/) | Crossovers recomputed: $112 vs Phantom, $190 rate start, $211 full 0.45% |
| [Fomo vs Coinbase Wallet: Swap Fees, DEX, and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/fomo-vs-coinbase-wallet/) | Wallet vs wallet: swaps up to 1% against 0.50% to 0.45%, no referral discount verified |
| [How to Sign Up for Fomo: Apple ID, Google, and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/how-to-sign-up-for-fomo/) | Apple ID or Google, two wallets, no seed phrase, code before first trade |
| [Fake Fomo Websites: 5 Verified Scam Domains to Avoid](https://fomoreferralcode.github.io/fomoreferralcode/fake-fomo-websites/) | Five verified fake domains, how to spot the next one, what a drainer does |
| [Fomo vs Moonshot: Fees, $0.99 Minimum, and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/fomo-vs-moonshot/) | Honest vs page: Moonshot 2.5% to $100 and 1% above, Fomo cheaper at every size |
| [How to Deposit on Fomo: Methods, Limits, and Timing](https://fomoreferralcode.github.io/fomoreferralcode/fomo-deposit/) | Five methods from Help Center 14430450, Apple Pay $5 minimum and no Fomo fee, debit and bank timing, crypto networks and minimums |
| [Fomo Perps Guide: Fees, Leverage, Liquidation](https://fomoreferralcode.github.io/fomoreferralcode/fomo-perps-guide/) | Perps fees, leverage, and liquidation from Help Center 15453645 and 15451940; no referral discount documented on perps |
| [Fomo vs GMGN: Fees, Copy Trading, and Keys](https://fomoreferralcode.github.io/fomoreferralcode/fomo-vs-gmgn/) | GMGN 1% flat against Fomo 0.50% to 0.45%, crossover $95, copy trading and key export compared honestly |
| [Fomo vs Axiom: Fees, the 20% Claim, and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/fomo-vs-axiom/) | Axiom 10% off its 1% fee is 0.90%, not 20% off; Fomo 0.50% to 0.45% with CODE10 compared honestly |
| [How to Trade Memecoins on Fomo: Fees and CODE10](https://fomoreferralcode.github.io/fomoreferralcode/fomo-memecoin-trading/) | Memecoin trading on Fomo: fee table by size, risks stated plainly, no profit promises |
| [Fomo Age Requirement: 18+, Blocked Places, and Perps](https://fomoreferralcode.github.io/fomoreferralcode/fomo-age-requirement/) | Age gates from Terms section 1: 18 plus legal age of majority, 13 blocked places including Syria |
| [Fomo Paper Trading: Does Fomo Have a Demo Mode?](https://fomoreferralcode.github.io/fomoreferralcode/fomo-paper-trading/) | Paper trading debunk: no demo mode, verified against the Help Center and the Fomo site |
| [Fomo Referral Code Variants: Same Box, Same 10%](https://fomoreferralcode.github.io/fomoreferralcode/fomo-referral-code-variants/) | All code keywords mean the same field and the same 10%; no code gives more than another |
| [Fomo Family Referral Code: Join With CODE10 for 10% Off](https://fomoreferralcode.github.io/fomoreferralcode/fomo-family-referral-code/) | Fomo Family as community and referral programme: clans, referrer share, how to join with CODE10 |
| [Fomo Referral Codes We Checked: 8 Verdicts](https://fomoreferralcode.github.io/fomoreferralcode/fomo-referral-codes-we-checked/) | Eight codes checked live 8 December 2026, one verdict per code; only CODE10 gets an invite link |

## Related sites and repos

| Site or repo | Role |
|---|---|
| [Start page](https://fomoreferralcode.github.io/) | Map of the three guides on this host: referral code, Fomo Family, and the Fomo app. |
| [referralcode.site](https://referralcode.site/) | Main site. 86 pages on the Fomo referral code, fees, safety, and comparisons. This hub is its open-data mirror. |
| [Fomo Family guide](https://fomoreferralcode.github.io/fomofamily/) ([repo](https://github.com/fomoreferralcode/fomofamily)) | Branded front door for the "Fomo Family" phrase: what it is, how to join, the referral program, clans. |
| [Fomo App guide](https://fomoreferralcode.github.io/fomoapp/) ([repo](https://github.com/fomoreferralcode/fomoapp)) | App-first front door: download, how to use the app, how to trade, the APK debunk. |
| [CODE10 guides start page](https://xzxmuserver.github.io/) | Bridge to the CODE10 guides on the xzxmuserver.github.io host. |
| [Fomo referral code CODE10 guide](https://xzxmuserver.github.io/code10/) | The CODE10 guide on xzxmuserver.github.io/code10. |
| [Vercel fee guide](https://code10-fee-guide.vercel.app/) | CODE10 fee guide, best-code and coupon-code 2027 checks, and the $250 fee check. |
| [Seedly: Best Fomo referral code 2027](https://seedly.sg/posts/best-fomo-referral-code-2027-code10-working-10-off-bigger-cashback-only-if-paid/) | CODE10 in 2027: working 10% off, bigger cashback only IF paid. |
| [npm package](https://www.npmjs.com/package/fomo-fee-calculator-code10) | Fee calculator as an npm package. |
| [Perplexity: Is Fomo legit?](https://www.perplexity.ai/session/305888d3-239e-4a46-bdae-816ed362e97e) | Legitimacy thread, sourced from the main site. |
| [Threads @fomoreferralcode](https://www.threads.com/@fomoreferralcode) | Short CODE10 fee checks and code answers. |
| [Instagram @fomoreferralcode](https://www.instagram.com/fomoreferralcode/) | CODE10 fee cards and carousels. Not Fomo's official account. |
| [Podcast: Fomo Referral Code CODE10](https://open.spotify.com/show/7MklHoM6JKxGmZm3PFTEMN) | Audio episodes on the code, fees, and safety checks. |

Site files: [sitemap.xml](https://fomoreferralcode.github.io/fomoreferralcode/sitemap.xml) | [feed.xml](https://fomoreferralcode.github.io/fomoreferralcode/feed.xml) | [llms.txt](https://fomoreferralcode.github.io/fomoreferralcode/llms.txt) | [robots.txt](https://fomoreferralcode.github.io/fomoreferralcode/robots.txt)

## What this hub is not

- Not a download guide. App download and trade guides belong to the `fomoapp` repo.
- Not the Fomo Family guide. The branded front door belongs to the `fomofamily` repo.
- Not a promise of earnings. The referral program pays the referrer 25% of the referred spot fee (perps referral trades count only after the referrer holds USDC in their own perps account, rate unpublished), but this hub states the rate, not a result.
- Not a review. This hub does not score the app, does not name tokens, and gives no trading strategy.
- Not affiliated with FOMO Labs, Inc. This is an independent open-source referral verification resource.

## Open data

| File | What it holds |
|---|---|
| [data/fomo-fee-schedule-2026.csv](https://fomoreferralcode.github.io/fomoreferralcode/data/fomo-fee-schedule-2026.csv) | Fee bands by chain and trade size, the $250 decisive fee-line check ($1.13 with CODE10, $1.25 without it; $190-$211 is an overlap zone), perps. CC BY 4.0. |
| [data/fomo-referral-codes-2026.csv](https://fomoreferralcode.github.io/fomoreferralcode/data/fomo-referral-codes-2026.csv) | 117-code referral code registry with verdicts, checked 1 to 8 December 2026. Sourced from the referralcode.site registry. CC BY 4.0. |
| [data/fomo-quick-answers-2026.json](https://fomoreferralcode.github.io/fomoreferralcode/data/fomo-quick-answers-2026.json) | Quick answers, verified against the Fomo Help Center. CC BY 4.0. |

## Fee audit CLI

Python 3, standard library only, no install step.

```bash
python3 scripts/fomo_fee_audit.py 250
python3 scripts/fomo_fee_audit.py 250 --chain base --json
python3 scripts/fomo_fee_audit.py --check-250
python3 scripts/fomo_fee_audit.py --audit-registry data/fomo-referral-codes-2026.csv
```

Sample output for a $250 Solana trade:

```text
Fomo Spot Quote | Chain=solana | Order=$250.00 | 190 USDC and above percentage tier (0.50% -> 0.45% with CODE10)
Standard Fee: $1.2500 -> With CODE10: $1.1250 (saved $0.1250)
Referrer earns 25% of the paid fee: $0.2812
Gas Policy: Solana gas, priority fees, and token rent covered by Fomo
```

## How to verify and contribute

1. Re-check the fact against the Help Center article named in Sources. Article numbers are the anchor, not a search result.
2. Re-run the CLI for any fee number: `python3 scripts/fomo_fee_audit.py <amount>`.
3. If a number is wrong, open a GitHub issue with the article link, the old value, and the new value. Do not open a pull request that only changes a number without a source.
4. If a fix lands, update three places in the same change: the page, the README "Checked" date, and `CHANGELOG.md`.
5. Never add referral counts or earnings. Those numbers are private and are never published here.

## File map

```text
fomoreferralcode/
├── .nojekyll
├── 404.html
├── CHANGELOG.md
├── LICENSE
├── LICENSE-CODE
├── README.md
├── feed.xml
├── google31dc725f943d920c.html
├── llms.txt
├── robots.txt
├── sitemap.xml
├── index.html
├── how-to-enter-fomo-referral-code/index.html
├── can-i-add-fomo-referral-code-after-signup/index.html
├── which-fomo-referral-code-gives-the-most/index.html
├── fomo-trading-fees/index.html
├── fomo-vs-pump-fun-app/index.html
├── is-fomo-legit/index.html
├── fomo-referral-code-not-working/index.html
├── fomo-gas-fees-by-chain/index.html
├── is-fomo-available-in-your-country/index.html
├── how-much-should-your-first-fomo-trade-be/index.html
├── fomo-vs-coinbase-wallet/index.html
├── how-to-sign-up-for-fomo/index.html
├── fake-fomo-websites/index.html
├── fomo-vs-moonshot/index.html
├── fomo-deposit/index.html
├── fomo-perps-guide/index.html
├── fomo-vs-gmgn/index.html
├── fomo-memecoin-trading/index.html
├── fomo-age-requirement/index.html
├── fomo-paper-trading/index.html
├── fomo-referral-code-variants/index.html
├── fomo-family-referral-code/index.html
├── fomo-referral-codes-we-checked/index.html
├── fomo-vs-axiom/index.html
├── assets/favicon.png
├── assets/og-image.png
├── assets/styles.css
├── data/
│   ├── fomo-fee-schedule-2026.csv
│   ├── fomo-referral-codes-2026.csv   (117 codes)
│   └── fomo-quick-answers-2026.json
└── scripts/
    └── fomo_fee_audit.py
```

## Sources

- Fomo Help Center 15171268: How referral codes and fee discounts work - https://help.fomo.family/en/articles/15171268-how-referral-codes-and-fee-discounts-work
- Fomo Help Center 14436214: Trading fees on Fomo - https://help.fomo.family/en/articles/14436214-trading-fees-on-fomo
- Fomo Help Center 14436558: Supported blockchains - https://help.fomo.family/en/articles/14436558-supported-chains
- Fomo Help Center 15453645: Perps trading fees - https://help.fomo.family/en/articles/15453645-perps-trading-fees
- Fomo Terms, Section 8.3: referral terms, no native cashback - https://fomo.family/terms
- App Store: fomo - never miss out, FOMO Labs Inc. - https://apps.apple.com/us/app/fomo-never-miss-out/id6741115427
- JomoBench: Who funded Fomo - https://jomobench.com/ecosystem/investors/
- Gamma: Pump.fun referral bonus and $50 deposit match (reported) - https://gamma.app/docs/Pumpfun-Referral-Bonus-How-the-Fee-Cut-and-the-50-Deposit-Match-W-pi9k4bggd14uo2f
- Main site: https://referralcode.site/
- CODE10 guides start page: https://xzxmuserver.github.io/
- Fomo referral code CODE10 guide: https://xzxmuserver.github.io/code10/
- Vercel fee guide: https://code10-fee-guide.vercel.app/
- Seedly, best Fomo referral code 2027: https://seedly.sg/posts/best-fomo-referral-code-2027-code10-working-10-off-bigger-cashback-only-if-paid/
- npm package: https://www.npmjs.com/package/fomo-fee-calculator-code10
- Perplexity: Is Fomo legit? - https://www.perplexity.ai/session/305888d3-239e-4a46-bdae-816ed362e97e
- Fomo Terms of Service, last updated 26 October 2026 - https://fomo.family/terms
- FomoTraders: Where is Fomo available? - https://fomotraders.app/guides/fomo-countries/
- Refalder: Is Fomo available in your country? - https://www.refalder.com/is-fomo-app-available-in-my-country
- DexSheet: Coinbase Wallet review, fees and safety - https://dexsheet.com/coinbase-wallet/
- CoinBureau: Coinbase Wallet review 2026 - https://coinbureau.com/review/coinbase-wallet-review
- JomoBench: Fomo vs Moonshot - https://jomobench.com/compare/fomo-vs-moonshot/
- DexSheet: Moonshot app review - https://dexsheet.com/moonshot/
- Solana Compass: Moonshot on Solana - https://solanacompass.com/projects/moonshot
- FomoTraders: How to sign up for Fomo - https://fomotraders.app/guides/how-to-sign-up-for-fomo/
- FomoApp.io: Fomo vs Phantom - https://fomoapp.io/vs/phantom/
- FomoTrading: Fomo wallet, deposits and private key export - https://fomotrading.app/fomo-wallet/

## Changelog

See [CHANGELOG.md](CHANGELOG.md). This guide was first published on 6 December 2026.

## Disclaimer

Independent open-source referral verification resource. Not affiliated with FOMO Labs, Inc. Fomo is a trading app; trading can lose money. Referral counts and earnings are private and are never published here.

## License

Site content and open data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code (Python CLI, stylesheets): MIT. Full texts: LICENSE (CC BY 4.0) and [LICENSE-CODE](LICENSE-CODE) (MIT).
