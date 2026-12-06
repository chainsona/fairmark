## FairMark v1.0.0 — Solana Seeker Release

**See the real price.** Pre-trade execution intelligence for tokenized stocks on Solana Seeker.

### Highlights
- **Global Consensus Engine (`https://fairmark.chainsona.dev`):** OI-weighted trimmed median across 69–100 live venues per RWA, recomputed `(mark - index) / index` basis, fake-OI trap exclusion, and 1g/1oz unit-scale mismatch protection.
- **Solana Mint Ranking & Safety:** Slippage-adjusted ranking, colliding-ticker alerts, CoinGecko onchain `GT Score`, `Mint/Freeze Authority` flags, Top-10 concentration badges, and relative liquidity depth bars.
- **1-Tap Seeker Execution:** Live Jupiter V0 quotes (`You Pay -> Est. Receive`), Overpay Guardrail (`>100 bps`), Seed Vault signing via `@solana-mobile/seeker-connect-react-native`, horizontal swipe category tabs in Markets, and Mainnet/Devnet Solana Memo Consensus Proofs.
- **Native Android OS & Seeker Pass Integrations:** Home-Screen Widget (`FairMarkWidgetProvider`), Android Share Sheet (`ACTION_SEND`) & Text Selection (`ACTION_PROCESS_TEXT`) resolving both `$TICKER` and raw SPL mints, plus `.skr`, SGT Hardware Pass, and liquid + staked `SKR` detection with Privacy Mode.

### Install on Solana Seeker (`arm64-v8a` Optimized APK)
1. Download `fairmark-v1.0.0-seeker.apk` below.
2. Install via Seeker file manager or `adb install -r fairmark-v1.0.0-seeker.apk`.
3. Zero configuration required—defaults to our live proxy at `https://fairmark.chainsona.dev` ([Privacy Policy](https://fairmark.chainsona.dev/privacy) · [Terms of Use](https://fairmark.chainsona.dev/terms); override proxy anytime under **Seeker -> Network & Advanced**).

*Data by Coingecko API · Consensus marks, rankings, and risk labels are computed by FairMark.*
