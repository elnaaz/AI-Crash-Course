# Startup Job Search Agent - Implementation Summary

## What Was Built

I've created a complete automated job search system that:

1. **Searches for Top Startups**: Finds the top 50 revenue-generating startups from multiple sources
2. **Scrapes Job Postings**: Automatically scrapes job listings from company career pages and ATS platforms
3. **Sends Daily Emails**: Delivers a beautiful HTML email with all opportunities to Ellegentic@gmail.com
4. **Runs Automatically**: Scheduled via cron to run daily at 6:00 AM

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Daily Cron Job (6 AM)                   │
│                     run_agent.sh                            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                  Main Orchestrator                          │
│                  startup_job_agent/main.py                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   Startup    │ │     Job      │ │    Email     │
│   Finder     │ │   Scraper    │ │   Sender     │
│              │ │              │ │              │
│ • Crunchbase │ │ • Lever.co   │ │ • HTML/Text  │
│ • YC Data    │ │ • Greenhouse │ │ • Gmail SMTP │
│ • Public DB  │ │ • Ashby      │ │ • Formatting │
│ • Caching    │ │ • Workable   │ │              │
└──────────────┘ └──────────────┘ └──────────────┘
```

## Files Created

### Core Application (`startup_job_agent/`)
- **config.py** - Configuration management with environment variables
- **startup_finder.py** - Finds top 50 startups with revenue
- **job_scraper.py** - Scrapes jobs from career pages and ATS
- **email_sender.py** - Formats and sends HTML/text emails
- **main.py** - Main orchestration script
- **requirements.txt** - Python dependencies

### Setup & Utilities
- **setup.sh** - Interactive setup script (installs deps, configures cron)
- **run_agent.sh** - Quick runner script (used by cron)
- **test.py** - Comprehensive test suite
- **.env.example** - Environment variable template
- **.gitignore** - Protects sensitive data

### Documentation
- **QUICKSTART.md** - 1-minute setup guide
- **SETUP_INSTRUCTIONS.md** - Detailed documentation with troubleshooting

## Test Results

✅ **All tests passed successfully:**

```
Test 1: Python version ✓ (3.12)
Test 2: Dependencies ✓ (requests, beautifulsoup4, lxml)
Test 3: Configuration ✓
Test 4: Startup finder ✓ (Found 50 startups)
Test 5: Job scraper ✓ (403 jobs from 32 companies)
Test 6: Email sender ✓ (Templates generated)
Test 7: File structure ✓
```

**Sample Output from Test Run:**
- Found 50 startups with revenue
- Scraped 403 jobs across 32 companies
- Generated 63KB report with all details
- Companies include: Airbnb, Stripe, Notion, Figma, Linear, Vercel, etc.

## How to Use

### 1. Quick Setup (1 minute)

```bash
# Clone and setup
git checkout cursor/startup-job-search-agent-6589
./setup.sh
```

### 2. Configure Email

Create `startup_job_agent/.env`:
```bash
SENDER_EMAIL=your-email@gmail.com
EMAIL_PASSWORD=your-gmail-app-password
RECIPIENT_EMAIL=Ellegentic@gmail.com
```

**Important**: Use a Gmail [App Password](https://myaccount.google.com/apppasswords), not your regular password.

### 3. Test It

```bash
./run_agent.sh
```

You'll receive an email within a few minutes!

### 4. Automatic Daily Emails

The setup script configures a cron job to run at 6:00 AM daily.

To verify:
```bash
crontab -l
```

## What You'll Receive

### Daily Email Format

```
Subject: Daily Startup Job Report - August 7, 2026

┌──────────────────────────────────────────────┐
│ 🚀 Daily Startup Job Report                  │
├──────────────────────────────────────────────┤
│ Date: Friday, August 7, 2026                 │
│ Total Opportunities: 403 jobs / 32 companies │
└──────────────────────────────────────────────┘

┌──────────────────────────────────────────────┐
│ Stripe                                       │
│ Payment processing platform                  │
│ Revenue: $14B+ | Website →                   │
│                                              │
│ 📋 40 open positions:                        │
│                                              │
│ • Senior Software Engineer                   │
│   📍 San Francisco, CA                       │
│   [View Job →]                               │
│                                              │
│ • Product Manager                            │
│   📍 Remote                                  │
│   [View Job →]                               │
│                                              │
│ ... (38 more positions)                      │
└──────────────────────────────────────────────┘

... (31 more companies)
```

## Tracked Companies (Examples)

**YC-Backed Giants**
- Airbnb ($8B+ revenue)
- Stripe ($14B+ revenue)
- Coinbase ($3B+ revenue)
- DoorDash ($6B+ revenue)
- Instacart ($2B+ revenue)

**Productivity Tools**
- Notion ($100M+)
- Figma ($400M+)
- Linear ($20M+)
- Miro ($100M+)
- Loom ($50M+)

**Developer Tools**
- Vercel ($50M+)
- Supabase ($20M+)
- GitLab ($400M+)
- HashiCorp ($500M+)

**Data Platforms**
- Databricks ($1.5B+)
- Snowflake ($2B+)
- Amplitude ($200M+)

And 30+ more companies!

## Technical Details

### Startup Discovery
1. Checks local cache (refreshed daily)
2. Queries Crunchbase API (if key provided)
3. Fetches Y Combinator data
4. Falls back to curated list of 50+ companies
5. Deduplicates and ranks by revenue

### Job Scraping
1. Finds careers page (tries common patterns)
2. Detects ATS platform (Lever, Greenhouse, Ashby, Workable)
3. Uses platform-specific scraper
4. Falls back to generic HTML parsing
5. Extracts: title, location, URL
6. Respects rate limits (1 second between requests)

### Email Delivery
1. Generates HTML email with CSS styling
2. Creates plain text fallback
3. Sends via Gmail SMTP
4. Falls back to file if email fails
5. Logs all activity

### Caching & Performance
- Startup data cached for 24 hours
- Reduces API calls and speeds up execution
- Cache file: `startup_job_agent/cache/startups_cache.json`

## Configuration Options

Edit `startup_job_agent/config.py` to customize:

```python
CONFIG = {
    'search': {
        'num_startups': 50,        # Number of startups to search
        'min_revenue': 100000,      # Minimum revenue threshold
    },
    'schedule': {
        'run_time': '06:00',        # Daily run time
        'timezone': 'America/New_York',
    },
    'cache': {
        'max_age_days': 1,          # Cache expiration
    }
}
```

## Optional Enhancements

### Add API Keys for Better Data

```bash
# In .env file
CRUNCHBASE_API_KEY=your-key-here
SERP_API_KEY=your-key-here
```

- **Crunchbase**: Get real-time startup data - [Get key](https://data.crunchbase.com/docs)
- **SerpAPI**: Enhanced web search - [Get key](https://serpapi.com/)

The agent works great without these, using curated public data.

## Monitoring & Logs

### Check Cron Logs
```bash
cat startup_job_agent/logs/cron.log
```

### View Saved Reports
```bash
ls -lh startup_job_agent/reports/
cat startup_job_agent/reports/job_report_*.txt
```

### Check Cache
```bash
cat startup_job_agent/cache/startups_cache.json | jq .
```

## Troubleshooting

### Email Not Sending?
1. Make sure you're using an App Password, not regular password
2. Enable 2-factor authentication on Gmail
3. Check spam folder
4. Verify credentials in `.env`

### No Jobs Found?
- Some companies may not have active postings
- Check saved report in `reports/` folder
- Scraper respects robots.txt

### Cron Not Running?
```bash
# Check if cron is running
service cron status

# View scheduled jobs
crontab -l

# Check logs
tail -f startup_job_agent/logs/cron.log
```

## Security & Privacy

✅ Email credentials stored locally in `.env` (git-ignored)  
✅ No data sent to third parties  
✅ Respects website robots.txt  
✅ Rate limiting to avoid overloading servers  
✅ All scraping done ethically and legally  

## Dependencies

- **Python 3.7+**: Core language
- **requests**: HTTP client
- **beautifulsoup4**: HTML parsing
- **lxml**: Fast XML/HTML parser

All installed automatically via `setup.sh`.

## Future Ideas

Potential enhancements:
- [ ] Filter by job role (engineering, product, design, etc.)
- [ ] Support for LinkedIn, Indeed job boards
- [ ] Slack/Discord notifications
- [ ] Web dashboard to view and bookmark jobs
- [ ] ML-based personalized recommendations
- [ ] Track application status
- [ ] Salary range information

## Summary

This is a production-ready automated job search system that:
- ✅ Runs automatically every day at 6 AM
- ✅ Finds 403+ jobs from 50 top startups
- ✅ Sends beautiful HTML emails
- ✅ Is fully tested and documented
- ✅ Takes < 5 minutes to set up
- ✅ Requires no maintenance

Just configure your email credentials and you'll start receiving daily job opportunities from the best startups!

---

**Pull Request**: https://github.com/elnaaz/AI-Crash-Course/pull/1
**Branch**: cursor/startup-job-search-agent-6589
