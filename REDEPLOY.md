# The Scribe — recovery and portable deployment

Use the existing Discord application, not a new bot. Deploy exactly one running instance. Stop or disable any recovered Altare instance before starting the replacement. If you cannot confirm the old instance is stopped, resetting the bot token in Discord Developer Portal invalidates its old token; save the new token only in the new host's secret store.

## Host requirements
A continuously running Python 3.12 worker or Docker service, outbound HTTPS and WebSocket access, and persistent storage. No inbound HTTP listener or public domain is needed. Use a worker service rather than a web service requiring a listening port. Dockerfile is provided; mount a persistent volume at /data. Set SCRIBE_DATA_DIR=/data for Docker, or a writable persistent directory on a native Python host. Native build: pip install -r requirements.txt. Start: python -u bot.py.

## Environment
See .env.redeploy.example. Copy to .env only for local Docker use; never commit the real file. On a managed host enter variables in the secret/environment UI. DISCORD_BOT_TOKEN is mandatory. DISCORD_GUILD_ID is the existing Weaverium server. Enable Server Members Intent and Message Content Intent in Discord Developer Portal for the corresponding true settings. AI is deliberately off in the template until a valid Gemini key is configured. Enable AI_ENABLED and AI_PUBLIC_CHAT when desired. Do not paste secrets into chat or repository files.

## Restore data before starting
If Altare supplies a consistent SQLite backup, place it at SCRIBE_DATA_DIR/scribe.sqlite3 before the first start. Do not overwrite a live database. Validate an offline copy with Python sqlite3 PRAGMA integrity_check. If the original is unavailable, the bot creates a new database; historical tickets, stored settings, counters, membership overwrite restoration records and prior automation state are not reconstructed. Discord roles, messages and channel permissions live on Discord and are not reset by startup. Existing per-member channel denies may need manual recovery if the old overwrite journal is lost; do not bulk reapply membership access blindly.

## Local Docker
Copy .env.redeploy.example to .env, fill secrets, then docker compose up -d --build. Inspect docker compose logs --tail=100 scribe. The named volume persists across container recreation; never run docker compose down -v unless intentionally deleting data. For a native host use a virtual environment and the native build/start commands above.

## Validation
Check runtime logs for successful Discord login, then /sweep status in #scribe-office. Test a harmless command and preference selection. Confirm role hierarchy and effective permissions. Inspect native onboarding in Discord; do not rerun migration or announcement merely because hosting changed. Check /membership_access apply:False before any permission changes. Daily sweep and membership enforcement are off by default on a fresh database. Only resume after reviewing recovered membership state. Never enable automated kicking on an unverified restoration. Existing announcement duplicate detection also needs verification.

## Backup
Run python backup_scribe.py /secure-backup-destination on the running host with the same SCRIBE_DATA_DIR. It creates a consistent SQLite snapshot using the online backup API, verifies integrity, and does not include secrets. Transfer snapshots to encrypted offsite storage with restricted access and test restoration periodically. This script is manual; no recurring backup job has been configured.
