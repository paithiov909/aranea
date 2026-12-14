"""Run the installed npx entrypoint using the existing PTY assertions."""
from terminal_smoke import scenario, exit_status

scenario(['npx', '--no-install', 'aranea'], exit_status)
