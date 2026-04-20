# Auto Easy - LinkedIn Auto Job Applier

Automated LinkedIn Easy Apply bot that searches for relevant jobs, answers application questions, and applies on your behalf.

## Setup

### Prerequisites
- Python 3.10+
- Google Chrome (latest)

### Installation

1. Clone the repo:
   ```bash
   git clone git@github.com:naveenmorla1901/auto-easy.git
   cd auto-easy
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install undetected-chromedriver pyautogui setuptools openai flask flask-cors google-generativeai python-dotenv
   ```

4. Copy `.env.example` to `.env` and fill in your details:
   ```bash
   cp .env.example .env
   ```

5. Edit `.env` with your LinkedIn credentials, API keys, and personal information.

6. Configure search preferences in `config/search.py` (job titles, filters, location).

7. Configure application settings in `config/settings.py` (click delays, stealth mode, etc).

## Usage

```bash
# Run the bot
python runAiBot.py

# View applied jobs history (optional)
python app.py
# Then open http://localhost:5000
```

## Configuration Files

| File | Purpose |
|------|---------|
| `.env` | Credentials, API keys, personal info (never committed) |
| `config/search.py` | Job search terms, filters, experience level |
| `config/settings.py` | Bot behavior: click delays, stealth mode, Chrome settings |
| `config/questions.py` | Application answers: headline, summary, cover letter |

## Security

- All sensitive data is loaded from `.env` via environment variables
- `.env` is gitignored and never committed
- `stealth_mode = True` uses undetected-chromedriver to avoid bot detection
- Random delays between clicks (1.8-3s) and between applications (30-60s)

## Disclaimer

This program is for educational purposes only. Please comply with LinkedIn's terms of service. Usage is at your own risk.

## License

GNU Affero General Public License v3.0 - See [LICENSE](LICENSE) for details.
