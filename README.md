# Rem Client

Rem Client is a rebranded, independently maintained fork of Polyfrost OneLauncher / OneClient.

This repository contains the Windows build pipeline. The workflow checks out the pinned upstream source revision, applies the Rem Client rebrand, compiles the Rust app on a Windows runner, and uploads both the NSIS installer and the corresponding rebranded source archive.

## Build it

Open **Actions → Rem Client Windows Installer → Run workflow**. The workflow also runs when a commit is pushed to `main`.

When it succeeds, open the run and download the `RemClient-Windows-Build` artifact. It contains:
- `RemClient-Setup-0.1.0.exe`
- `RemClient-Source-0.1.0.zip`

## Build-time service configuration

The build works without these optional repository Actions secrets, but some integrations will remain unavailable until they are configured:
- `REM_CLIENT_MICROSOFT_CLIENT_ID` — register a Rem Client Microsoft application for sign-in.
- `REM_CLIENT_CURSEFORGE_API_KEY` — enable CurseForge API features.
- `REM_CLIENT_DISCORD_CLIENT_ID` — optional Discord integration.
- `REM_CLIENT_SENTRY_DSN` — optional Rem-owned crash reporting.
- `REM_CLIENT_UPDATER_PUBKEY` — do not set this until Rem Client has its own signed update feed.

Automatic updates are disabled until Rem Client has its own signing key and update feed. Polyfrost backend integrations are documented in the generated source archive's `SERVICE-MIGRATION.md` and must be reviewed before public distribution.

## License

The launcher source is GPL-3.0-only. The build artifact includes the upstream `LICENSE`, `ATTRIBUTION.md`, and third-party notices. Preserve them when redistributing.