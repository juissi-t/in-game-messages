# Planets.nu In-game Messaging

This project aims to provide some utilities to make it easier to consume [Planets Nu](https://planets.nu/) in-game messages in various formats.

## Installation

Python 3.13 or above is required. The project uses [mise](https://mise.jdx.dev/) to install [uv](https://docs.astral.sh/uv/), which takes care of Python and the dependencies.

To install the `in-game-messages` command line tool, clone this repository and run the following in the repository directory:

```console
% mise trust
% mise install
% mise run install
```

The tool is installed to its own isolated environment. If you already have uv, you can run `uv tool install .` instead.

On Python 3.15, install with uv instead of pip: [Pycord](https://pycord.dev/) 2.8 does not declare support for 3.15 yet, so pip refuses to install it.

## Usage

The tool can be used to send messages from a game to Slack, or to export them to a CSV or a mailbox file. Additionally, you can export messages from all of your running games to a mailbox file.

Running the tool always requires either your Planets Nu username and password, or your API key, to connect to the site API. The easiest way to use them is to export them as environment variables:

```console
% export PLANETS_API_KEY="xxxxxxxx-yyyy-zzzz-aaaa-bbbbbbbbbbbb"
# OR
% export PLANETS_USERNAME="<your username>"
% export PLANETS_PASSWORD="<your password>"
```

Alternatively, you can set the credentials as options, either before or after the `send` or `export` command. Options override environment variables:

```console
% in-game-messages --planets-api-key="xxxxxxxx-yyyy-zzzz-aaaa-bbbbbbbbbbbb" <COMMAND>
# OR
% in-game-messages --planets-username="<your username>" --planets-password="<your password>" <COMMAND>
```

The tool exits with a non-zero status if something fails, for example if it can't log in or fetch messages. Not having any messages is not a failure.

### Sending messages to Slack

To send messages to a Slack channel, you need to specify the game ID, race ID, Slack channel ID (channel name might work too, but is not guaranteed) and give a Slack bot token. Using environment variables:

```console
% export PLANETS_API_KEY="<your API key>"
% export PLANETS_GAME_ID="123456"
% export PLANETS_RACE_ID="7"
% export SLACK_BOT_TOKEN="<your Slack bot token>"
% export SLACK_CHANNEL_ID="<your Slack channel ID>"
% in-game-messages send slack
INFO:in_game_messages.cli:Fetching messages for game 123456.
INFO:in_game_messages.cli:Sending messages from game 123456 to Slack.
INFO:in_game_messages.outbox:Message <5065809.0@123456.planets.nu> sent successfully.
INFO:in_game_messages.cli:Messages sent.
```

Using command line options:

```console
% in-game-messages send --planets-api-key="<your API key>" --planets-game-id="123456" --planets-race-id="7" slack --slack-bot-token="<your Slack bot token>" --slack-channel-id="<your Slack channel ID>"
INFO:in_game_messages.cli:Fetching messages for game 123456.
INFO:in_game_messages.cli:Sending messages from game 123456 to Slack.
INFO:in_game_messages.outbox:Message <5065809.0@123456.planets.nu> sent successfully.
INFO:in_game_messages.cli:Messages sent.
```

Messages sent to Slack are stored in a mailbox file in the directory where the command is run. If you remove some messages from the mailbox (or the file), those messages will be re-sent to Slack when you run the command again.

#### Command line options and environment variables when sending messages to Slack

| Option | Environment variable | Explanation |
| ------ | -------------------- | ----------- |
| `--slack-bot-token` | `SLACK_BOT_TOKEN` | Bot token from your [Slack bot app](https://slack.com/intl/en-fi/help/articles/115005265703-Create-a-bot-for-your-workspace) which has the required permissions to post to your Slack workspace. |
| `--slack-channel-id` | `SLACK_CHANNEL_ID` | Slack channel ID or name. |
| `--planets-api-key` | `PLANETS_API_KEY` | Your Planets.Nu API key. Mutually exclusive with username and password. |
| `--planets-username` | `PLANETS_USERNAME` | Your Planets.Nu username. Password also required. |
| `--planets-password` | `PLANETS_PASSWORD` | Your Planets.Nu password. Username also required. |
| `--planets-game-id` | `PLANETS_GAME_ID` | Game ID for the game you want to fetch messages from. |
| `--planets-race-id` | `PLANETS_RACE_ID` | Your player number in the game. This is the same as the race ID in games where each race has only one player. |

### Sending messages to Discord

To send messages to a Discord channel, you need to specify the game ID, race ID and Discord channel ID, and give a Discord bot token. Using environment variables:

```console
% export PLANETS_API_KEY="<your API key>"
% export PLANETS_GAME_ID="123456"
% export PLANETS_RACE_ID="7"
% export DISCORD_BOT_TOKEN="<your Discord bot token>"
% export DISCORD_CHANNEL_ID="<your Discord channel ID>"
% export DISCORD_USER_IDS="<space separated list of Discord user IDs who will be added to every thread>"
% in-game-messages send discord
```

Using command line options:

```console
% in-game-messages send --planets-api-key="<your API key>" --planets-game-id="123456" --planets-race-id="7" discord --discord-bot-token="<your Discord bot token>" --discord-channel-id="<your Discord channel ID>" --discord-user-ids="<space separated list of Discord user IDs>"
```

Messages sent to Discord are stored in a mailbox file in the directory where the command is run. If you remove some messages from the mailbox (or the file), those messages will be re-sent to Discord when you run the command again.

#### Command line options and environment variables when sending messages to Discord

| Option | Environment variable | Explanation |
| ------ | -------------------- | ----------- |
| `--discord-bot-token` | `DISCORD_BOT_TOKEN` | Bot token from your [Discord bot](https://docs.pycord.dev/en/stable/discord.html) which has the required permissions to post to your Discord server. |
| `--discord-channel-id` | `DISCORD_CHANNEL_ID` | Discord channel ID. |
| `--discord-user-ids` | `DISCORD_USER_IDS` | Space separated list of Discord user IDs who will be added to all threads, so that they receive notifications of new messages to threads. |
| `--planets-api-key` | `PLANETS_API_KEY` | Your Planets.Nu API key. Mutually exclusive with username and password. |
| `--planets-username` | `PLANETS_USERNAME` | Your Planets.Nu username. Password also required. |
| `--planets-password` | `PLANETS_PASSWORD` | Your Planets.Nu password. Username also required. |
| `--planets-game-id` | `PLANETS_GAME_ID` | Game ID for the game you want to fetch messages from. |
| `--planets-race-id` | `PLANETS_RACE_ID` | Your player number in the game. This is the same as the race ID in games where each race has only one player. |

### Sending messages to Discord using a webhook

If you don't want to create a bot, you can use a [webhook](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks), which can be created in the settings of the channel. Webhooks can't create threads, so replies are sent to the channel like other messages. They tell which message they are a reply to.

```console
% export PLANETS_API_KEY="<your API key>"
% export PLANETS_GAME_ID="123456"
% export PLANETS_RACE_ID="7"
% export DISCORD_WEBHOOK_URL="<your webhook URL>"
% in-game-messages send discord-webhook
```

Keep the webhook URL secret, as anyone who knows it can send messages to the channel. The URL can also be given with the `--discord-webhook-url` option. The other options are the same as for other services.

### Choosing what to send

By default, all earlier messages of the game are sent when you run the tool for the first time. To start from the current situation, run the command once with the `--mark-as-sent` option. After that, only newer messages are sent. If someone replies to a message marked as sent, the first reply is sent to the channel and later ones to its thread.

To see which messages would be sent without sending them, use the `--dry-run` option.

```console
% in-game-messages send slack --mark-as-sent
% in-game-messages send slack --dry-run
```

### Sending messages from all running games

To send messages from all your running games to the same channel, use the `--all-running` option. Game and race IDs are not needed. The name of the game is included in the messages. If sending messages from a game fails, the tool continues with the other games and exits with a non-zero status.

```console
% in-game-messages send slack --all-running
```

### Sending messages regularly

To send new messages regularly, run the tool for example with cron. There's also an [example for running the tool in Kubernetes](examples/kubernetes/README.md).

### Exporting messages to files

It's possible to export messages in either comma separated values (CSV) file or as a mailbox file. CSV file can be imported to a spreadsheet program for analysis, while mailbox can be imported to an e-mail client to read messages in a threaded view. To import the messages to [Thunderbird](https://www.thunderbird.net/), you can use the [ImportExportTools NG](https://addons.thunderbird.net/en-US/thunderbird/addon/importexporttools-ng/) add-on.

Similarly to sending messages to Slack, you can use either environment variables or command line options to specify your credentials and game settings. Using environment variables:

```console
% export PLANETS_API_KEY="<your API key>"
% export PLANETS_GAME_ID="123456"
% export PLANETS_RACE_ID="7"
# Export to a mailbox file
% in-game-messages export mbox 123456.mbox
INFO:in_game_messages.cli:Fetching messages for game 123456.
INFO:in_game_messages.cli:Saving messages from game 123456 to 123456.mbox.
INFO:in_game_messages.cli:Messages saved.
# Export to a CSV file
% in-game-messages export csv 123456.csv
INFO:in_game_messages.cli:Fetching messages for game 123456.
INFO:in_game_messages.cli:Saving messages from game 123456 to 123456.csv.
INFO:in_game_messages.cli:Messages saved.
```

To use command line options, please see the Slack example above.

#### Command line options and environment variables when exporting messages to files

| Option | Environment variable | Explanation |
| ------ | -------------------- | ----------- |
| `--planets-api-key` | `PLANETS_API_KEY` | Your Planets.Nu API key. Mutually exclusive with username and password. |
| `--planets-username` | `PLANETS_USERNAME` | Your Planets.Nu username. Password also required. |
| `--planets-password` | `PLANETS_PASSWORD` | Your Planets.Nu password. Username also required. |
| `--planets-game-id` | `PLANETS_GAME_ID` | Game ID for the game you want to fetch messages from. |
| `--planets-race-id` | `PLANETS_RACE_ID` | Your player number in the game. This is the same as the race ID in games where each race has only one player. If undefined, fetch messages for all players in the game (works only for finished games). |

### Exporting messages for all running games to mailboxes

You can also fetch messages for all your running games. This might be useful in case you want to read the messages in your local e-mail client. As an argument to the command you need to supply a directory to hold the mailbox files. The directory must exist before running the command. Game and race IDs are not needed.

```console
% export PLANETS_API_KEY="<your API key>"
% in-game-messages export running-to-mbox games/
INFO:in_game_messages.cli:Getting list of active games.
INFO:in_game_messages.cli:Found games: 420232
INFO:in_game_messages.cli:Fetching messages for game 420232.
INFO:in_game_messages.cli:Saving messages from game 420232 to games/Tanascuis Sector (420232).
INFO:in_game_messages.cli:Messages saved.
```

To use command line options, please see the Slack example above.

#### Command line options and environment variables when exporting messages from running games

| Option | Environment variable | Explanation |
| ------ | -------------------- | ----------- |
| `--planets-api-key` | `PLANETS_API_KEY` | Your Planets.Nu API key. Mutually exclusive with username and password. |
| `--planets-username` | `PLANETS_USERNAME` | Your Planets.Nu username. Password also required. |
| `--planets-password` | `PLANETS_PASSWORD` | Your Planets.Nu password. Username also required. |

## Development

Run `mise install` to install uv, and `mise run install-dev` to install the project and the development tools to `.venv`: [Ruff](https://docs.astral.sh/ruff/) for linting and code formatting, [ty](https://docs.astral.sh/ty/) for static type checking and [pytest](https://docs.pytest.org/en/stable/) for running tests.

| Command | Explanation |
| ------- | ----------- |
| `mise run test` | Run tests and check that enough of the code is covered. |
| `mise run test-all` | Run tests on all supported Python versions. |
| `mise run lint` | Lint, check formatting and check types. |
| `mise run format` | Format code and apply automatic lint fixes. |
| `mise run build` | Build the source distribution and wheel. |
| `mise run docker-build` | Build the container image. |

Make sure the tests and lint checks pass before opening a pull request. Tests are in the `tests` subdirectory - please add more tests when you add some features.

Dependencies are declared in `pyproject.toml` and locked in `uv.lock`. Use `uv add` and `uv lock --upgrade` to change them, and commit both files. If mise is not activated in your shell, prefix uv commands with `mise exec --`.

### Debugging

Use the `--debug` flag for the command to see more detailed output of what it is doing.

```console
% in-game-messages --debug export running-to-mbox games/
DEBUG:in_game_messages.cli:Debug logging enabled.
INFO:in_game_messages.cli:Getting list of active games.
DEBUG:urllib3.connectionpool:Starting new HTTPS connection (1): api.planets.nu:443
DEBUG:urllib3.connectionpool:https://api.planets.nu:443 "POST /account/mygames HTTP/1.1" 200 6337
INFO:in_game_messages.cli:Found games: 420232
INFO:in_game_messages.cli:Fetching messages for game 420232.
DEBUG:urllib3.connectionpool:Starting new HTTPS connection (1): api.planets.nu:443
DEBUG:urllib3.connectionpool:https://api.planets.nu:443 "POST /account/ingameactivity HTTP/1.1" 200 21848
INFO:in_game_messages.cli:Saving messages from game 420232 to games/Tanascuis Sector (420232).
DEBUG:in_game_messages.exporting:Writing messages to mbox games/Tanascuis Sector (420232)
DEBUG:in_game_messages.exporting:Wrote message <5166480.0@420232.planets.nu>
...
```

## Contributing

If you wish to share your new features and bug fixes, I'd be happy to receive them! Please fork this repository and create a [GitHub pull request](https://docs.github.com/en/free-pro-team@latest/github/collaborating-with-issues-and-pull-requests/about-pull-requests) with your changes. I'll review the pull request and merge it once I'm happy with the contents.

## Future ideas

Here's an unordered list of future improvements to the project:

- Package the project as a Python package and publish in GitHub.
- More command-line commands for different purposes, e.g. sending messages to other messaging systems than Slack.
- Sending messages from multiple games to game-specific channels.

## License

[MIT](LICENSE)
