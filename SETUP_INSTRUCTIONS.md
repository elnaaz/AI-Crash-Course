# Startup Job Search Agent 🚀

An automated agent that searches for top revenue-generating startups, scrapes their job postings, and sends you a daily email report with opportunities at 6 AM every morning.

## Features

- 🔍 **Automated Startup Discovery**: Finds the top 50 startups with revenue using multiple data sources
- 💼 **Job Scraping**: Automatically scrapes job postings from company career pages and ATS platforms
- 📧 **Daily Email Reports**: Sends beautifully formatted HTML emails with all opportunities
- ⏰ **Scheduled Execution**: Runs automatically every day at 6:00 AM
- 🎨 **Professional Formatting**: Clean, readable reports with company info and direct job links
- 💾 **Smart Caching**: Caches startup data to reduce API calls and improve performance

## Supported Job Platforms

The agent can scrape jobs from:
- Lever.co
- Greenhouse.io
- Ashby
- Workable
- Custom career pages

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Run Setup Script

```bash
chmod +x setup.sh
./setup.sh
```

The setup script will:
- Install Python dependencies
- Create configuration files
- Set up the daily cron job
- Guide you through email configuration

### 3. Configure Email

Edit `startup_job_agent/.env` with your credentials:

```bash
SENDER_EMAIL=your-email@gmail.com
EMAIL_PASSWORD=your-gmail-app-password
RECIPIENT_EMAIL=Ellegentic@gmail.com
```

**Important**: For Gmail, you must use an [App Password](https://myaccount.google.com/apppasswords), not your regular password.

#### How to Get a Gmail App Password:

1. Go to your [Google Account](https://myaccount.google.com/)
2. Select "Security"
3. Under "Signing in to Google," select "App Passwords"
4. Select "Mail" and "Other (custom name)"
5. Click "Generate"
6. Copy the 16-character password

### 4. Test the Agent

```bash
cd startup_job_agent
python3 main.py
```

This will run immediately and show you the results.

## Manual Usage

If you prefer to run the agent manually instead of scheduling:

```bash
cd startup_job_agent
python3 main.py
```

## Configuration

All configuration is in `startup_job_agent/.env`:

```bash
# Required: Email settings
SENDER_EMAIL=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
RECIPIENT_EMAIL=Ellegentic@gmail.com

# Optional: API keys for better data
CRUNCHBASE_API_KEY=your-key-here
SERP_API_KEY=your-key-here

# SMTP settings (default is Gmail)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Optional API Keys

For better startup data, you can add:

- **Crunchbase API**: [Get key here](https://data.crunchbase.com/docs)
- **SerpAPI**: [Get key here](https://serpapi.com/) (for enhanced web search)

The agent works without these keys using curated public data.

## Scheduling

The agent is scheduled via cron to run at 6:00 AM daily. To modify the schedule:

```bash
crontab -e
```

Find the line with `run_agent.sh` and modify the time:

```
# Format: minute hour day month weekday command
0 6 * * * /path/to/run_agent.sh    # 6:00 AM daily
0 9 * * * /path/to/run_agent.sh    # 9:00 AM daily
0 6 * * 1 /path/to/run_agent.sh    # 6:00 AM every Monday
```

## Project Structure

```
startup_job_agent/
├── config.py           # Configuration management
├── startup_finder.py   # Finds top startups with revenue
├── job_scraper.py      # Scrapes job postings
├── email_sender.py     # Sends formatted email reports
├── main.py            # Main orchestration script
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
├── cache/             # Cached startup data
├── reports/           # Saved reports (when email fails)
└── logs/              # Cron execution logs
```

## How It Works

1. **Startup Discovery**:
   - Checks cache for recent data (refreshed daily)
   - Fetches from Crunchbase API (if key provided)
   - Uses Y Combinator public data
   - Falls back to curated list of 50+ high-revenue startups

2. **Job Scraping**:
   - For each startup, finds their careers page
   - Detects and scrapes from known ATS platforms
   - Falls back to generic scraping for custom pages
   - Extracts: job title, location, and application URL

3. **Email Report**:
   - Generates beautiful HTML email with all jobs
   - Includes company info, revenue, and descriptions
   - Provides direct links to apply
   - Falls back to file if email fails

## Troubleshooting

### Email Not Sending

1. **Check your App Password**: Must be a Gmail App Password, not your regular password
2. **Check 2FA**: App Passwords require 2-factor authentication enabled
3. **Check spam folder**: First emails might go to spam
4. **Check logs**: `cat startup_job_agent/logs/cron.log`

### No Jobs Found

1. Some startups may not have active job postings
2. Some career pages may block scraping
3. Check the saved report in `startup_job_agent/reports/`

### Cron Not Running

1. Check cron is installed: `which cron`
2. Check cron is running: `service cron status`
3. View cron jobs: `crontab -l`
4. Check logs: `cat startup_job_agent/logs/cron.log`

### Permission Errors

```bash
chmod +x setup.sh
chmod +x startup_job_agent/main.py
```

## Advanced Configuration

Edit `startup_job_agent/config.py` to customize:

- Number of startups to search (default: 50)
- Minimum revenue threshold
- Cache expiration time
- Additional job platforms
- Email schedule timezone

## Logs

- **Cron logs**: `startup_job_agent/logs/cron.log`
- **Reports**: `startup_job_agent/reports/` (when email fails)
- **Cache**: `startup_job_agent/cache/startups_cache.json`

## Requirements

- Python 3.7+
- Linux/macOS (for cron)
- Gmail account (or other SMTP server)
- Internet connection

## Dependencies

- `requests`: HTTP requests
- `beautifulsoup4`: HTML parsing
- `lxml`: XML/HTML parser

## Privacy & Security

- Your email credentials are stored locally in `.env`
- No data is sent to third parties except email service
- Startup data is cached locally
- Respects robots.txt when scraping

## Contributing

Feel free to submit issues or pull requests for:
- Additional job platforms
- Better startup data sources
- Improved scraping logic
- Email template enhancements

## License

See LICENSE file for details.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs in `startup_job_agent/logs/`
3. Open a GitHub issue

## Disclaimer

This tool is for personal use. Please respect:
- Website terms of service
- Rate limiting
- robots.txt files
- Data privacy laws

---

**Made with ❤️ for job seekers in the startup ecosystem**
