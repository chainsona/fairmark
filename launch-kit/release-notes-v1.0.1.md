## FairMark v1.0.1 — Solana Seeker Release (Live in the dApp Store)

**See the real price.** Pre-trade execution intelligence for tokenized stocks on Solana Seeker.

`v1.0.1` is the build live in the Solana dApp Store (Release NFT [`Hgx9rukw3kmAJTYnMTFm9VRwPss2cxUQwdDg6ZjK9MR3`](https://solscan.io/token/Hgx9rukw3kmAJTYnMTFm9VRwPss2cxUQwdDg6ZjK9MR3)). It is `v1.0.0` with the permission and transport fixes the store review required.

### What's New
- **Fewer permissions:** `READ_EXTERNAL_STORAGE` and `WRITE_EXTERNAL_STORAGE` removed (unused Expo template defaults). Remaining: `INTERNET`, `VIBRATE`, `ACCESS_NETWORK_STATE`.
- **HTTPS only:** `android:usesCleartextTraffic` is no longer forced on in release builds; cleartext HTTP is debug-only.
- **Versioning:** `versionCode=2`, `versionName=1.0.1`, so an in-place update from `v1.0.0` installs cleanly.

### Highlights (unchanged from v1.0.0)
- **Global Consensus Engine (`https://fairmark.trade`):** OI-weighted trimmed median across 69–100 live venues per RWA, recomputed `(mark - index) / index` basis, fake-OI trap exclusion, and 1g/1oz unit-scale mismatch protection.
- **Solana Mint Ranking & Safety:** Slippage-adjusted ranking, colliding-ticker alerts, CoinGecko onchain `GT Score`, `Mint/Freeze Authority` flags, Top-10 concentration badges, and relative liquidity depth bars.
- **1-Tap Seeker Execution:** Live Jupiter V0 quotes (`You Pay -> Est. Receive`), Overpay Guardrail (`>100 bps`), Seed Vault signing via `@solana-mobile/seeker-connect-react-native`, and Mainnet/Devnet Solana Memo Consensus Proofs.
- **Native Android OS & Seeker Pass Integrations:** Home-Screen Widget (`FairMarkWidgetProvider`), Android Share Sheet (`ACTION_SEND`) and Text Selection (`ACTION_PROCESS_TEXT`) resolving both `$TICKER` and raw SPL mints, plus `.skr`, SGT Hardware Pass, and liquid + staked `SKR` detection with Privacy Mode.

### Install on Solana Seeker
1. **dApp Store (recommended):** open [`fairmark.trade/install`](https://fairmark.trade/install) on the device, or search **FairMark** in the dApp Store.
2. **Sideload:** download `fairmark-v1.0.1-seeker.apk` below and install via the Seeker file manager or `adb install -r fairmark-v1.0.1-seeker.apk`.
3. Zero configuration required—defaults to the live proxy at `https://fairmark.trade` ([Privacy Policy](https://fairmark.trade/privacy) · [Terms of Use](https://fairmark.trade/terms); override the proxy anytime under **Seeker -> Network & Advanced**).

**APK:** `arm64-v8a`, `42.6 MB`, RSA-2048 signed (`CN=FairMark, O=Soona`, `v2+v3`), SHA-256 `814bff09d8b75147fc5ff2d006b52fc7633922ea63678896ea87c15a09407a44`.

*Data by Coingecko API · Consensus marks, rankings, and risk labels are computed by FairMark.*
