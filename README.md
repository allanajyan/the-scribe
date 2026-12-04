# The Scribe — Weaverium Discord bot v1.1
Python 3.10+ recommended. Create a bot at https://discord.com/developers/applications and install it to your server with bot and applications.commands scopes. Grant Manage Channels, Manage Roles, View Channels, Send Messages, Read Message History. Do not grant Administrator. Put its role above the roles it manages. No privileged intents required.

Enable Discord Developer Mode, right-click server and Copy Server ID. Copy .env.example to .env and enter your bot token and server ID locally. Never share the token or commit .env.

macOS/Linux:
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env before running
python bot.py
```
Run /weaverium_setup with apply False to preview, then True to create. Only the server owner can invoke commands. /weaverium_beta grants or removes beta access for a selected member. Staff roles are assigned manually and are labels/channel access roles, not server-wide moderator grants. Existing same-name categories with different overwrites are skipped; existing channels are not modified. Setup may partially complete on failure; review permissions and rerun. Existing server roles and administrators may still affect visibility; test with a non-staff account before inviting users. The bot posts starter messages only for newly created channels. No public beta URL is included. The bot must be running for slash commands; created channels persist after stopping it. Syntax checked only; not tested against a live server.

Roles: Loreweaver (automatically assigned to server owner), Lorekeeper (staff access, manually assigned; no server-wide administrative permission by default), First Weaver (approved beta access). Existing roles from v1.0 are not deleted or migrated. Use on a fresh server for best results. Review role membership and hierarchy manually; member cache is not exhaustive.
