<!-- made v0.9.0 -->

# Madefile

Development tasks for [made](https://github.com/Tarektouati/made). made reads this file by default:

```text
made                        # list tasks
made run-ui                 # run a task
made run-ui --port 9000     # run a task with arguments, passed to its script
made --dry-run <task>       # show what a task would run without running it
```

### run-ui
Build the admin UI into the Python app and serve it with jukebox-admin ui. Arguments are passed to jukebox-admin ui (e.g. --port 9000).
```shell
npm --prefix admin-ui install
npm --prefix admin-ui run build -- --outDir ../jukebox/adapters/inbound/admin/static --emptyOutDir
# --emptyOutDir also removes the versioned .gitkeep that keeps the directory in git
touch jukebox/adapters/inbound/admin/static/.gitkeep
uv run --extra ui jukebox-admin ui "$@"
```

### run-soco
Open an interactive Python shell with SoCo objects ready to use. An optional argument sets the uri variable (default: spotify:album:3IvUwbVgAZSqNh06PVxwG7).
```shell
uv run python -i -c "
import sys

from soco.plugins.sharelink import ShareLinkPlugin
from rich.console import Console
from rich.table import Table

from jukebox.di_container import build_sonos_playback_target_resolver
from jukebox.adapters.outbound.players.sonos_player_adapter import SonosPlayerAdapter

player = SonosPlayerAdapter(
    sonos_playback_target_resolver=build_sonos_playback_target_resolver()
)
speaker = player.speaker
sharelink = ShareLinkPlugin(speaker)
uri = sys.argv[1] if len(sys.argv) > 1 else 'spotify:album:3IvUwbVgAZSqNh06PVxwG7'

table = Table(title='Dev Shell', show_header=True, header_style='bold cyan')
table.add_column('Variable', style='bold green')
table.add_column('Type', style='cyan')
table.add_column('Description')

table.add_row('player', type(player).__name__, 'SonosPlayerAdapter')
table.add_row('speaker', type(speaker).__name__, f'Sonos: {speaker.player_name}')
table.add_row('sharelink', type(sharelink).__name__, 'ShareLinkPlugin')
table.add_row('uri', type(uri).__name__, 'URI to play')

Console().print(table)
print()
" "$@"
```

### check
Run the Python checks run by CI.
```shell
uv run ruff check
uv run ruff format --check
uv run --extra api --extra ui ty check
uv run --extra api --extra ui pytest
```

### test
Run the Python tests. Arguments are passed to pytest (e.g. -k transition).
```shell
uv run --extra api --extra ui pytest "$@"
```

### check-ui
Run the admin UI checks run by CI.
```shell
npm --prefix admin-ui install
npm --prefix admin-ui run lint
npm --prefix admin-ui run format:check
npm --prefix admin-ui run build
npm --prefix admin-ui test
```
