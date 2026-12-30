# Marcy Lab Community Bot

A Discord bot with games and a community support website.

[Live Website](https://marcy-lab-community-bot.onrender.com)

## Features

- **Games**: NetNaval and Tic-Tac-Toe playable directly in Discord
- **Support Website**: Form for feedback, bug reports, and suggestions
- **Slack Integration**: Support tickets posted to a Slack channel

## Project Structure

```
Marcy-Lab-Community-Bot/
├── main.py                 # Discord bot entry point
├── Games/
│   ├── NetNaval-main/      # NetNaval game logic
│   └── Tic-Tac-Toe/        # Tic-Tac-Toe game logic
├── web/
│   ├── index.html          # Website homepage
│   ├── styles.css          # Custom styles
│   ├── server.js           # Node.js server (serves site + proxies tickets)
│   └── ticket-system/
│       ├── main.go         # Go ticket API + Slack notifications
│       └── go.mod          # Go module
├── Tests/
│   ├── test_tictactoe.py   # Tic-Tac-Toe tests
│   └── test_netnaval.py    # NetNaval tests
└── requirements.txt        # Python dependencies
```

## Running Locally

### Prerequisites

- Python 3.6+
- Node.js 18+
- Go 1.24+
- Discord bot token

### Discord Bot

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file:
   ```env
   DISCORD_TOKEN=your_bot_token_here
   ```

3. Run the bot:
   ```bash
   python main.py
   ```

### Website + Ticket API

1. Install Node dependencies in `web/`:
   ```bash
   cd web
   npm install
   ```

2. Set environment variables:
   ```env
   GO_SERVICE_URL=http://localhost:8080
   PORT=3000
   SLACK_BOT_TOKEN=xoxb-...
   SLACK_CHANNEL_ID=C...
   ```

3. Run the Go ticket service:
   ```bash
   cd web/ticket-system
   go run .
   ```

4. Run the Node server (in a new terminal):
   ```bash
   cd web
   node server.js
   ```

5. Open `http://localhost:3000`

## Deployment

The site is deployed on Render using the `render.yaml` blueprint:

- `marcy-ticket-api` (Go) — handles `/api/tickets` and posts to Slack
- `marcy-community-web` (Node) — serves the website and proxies to the Go service

See [render.yaml](render.yaml) for the full configuration.

## Discord Commands

### NetNaval
- `!netnaval` — Show NetNaval menu
- `!start` — Start a solo game
- `!challenge @user` — Challenge a member
- `!create` — Create an open lobby
- `!join <PIN>` — Join a room
- `!place A1 B2 C3` — Place ships
- `!fire B7` — Fire at a position
- `!stop` — End the game

### Tic-Tac-Toe
- `!ttt` — Show Tic-Tac-Toe menu
- `!ttt solo` — Play against the bot
- `!ttt challenge @user` — Challenge a member
- `!move <row> <col>` — Place your mark (1-3)
- `!ttt stop` — End the game

### General
- `!credits` — Show credits and website link

## Testing

Run the test suite with pytest:

```bash
python -m pytest Tests/ -v
```

## Contributing

Hello! If you would like to contribute to this project please feel free to make an issue to detail any bugs or features you would like to see added. If its deemed neccessary I will assign you that issue and you can begin working on it. Additonally if you created a pull request with changes you would like to see added I will review it and if it meets the standards of the project I will approve it and merge it in.

## License

This is under the [LICENSE](LICENSE) file.
