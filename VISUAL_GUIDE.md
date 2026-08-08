
# Startup Job Search Agent - Visual Guide

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                     ⏰  6:00 AM Daily                           │
│                     Cron Trigger                               │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  📂 Load Configuration                                          │
│  • Read environment variables from .env                         │
│  • Email: Ellegentic@gmail.com                                 │
│  • Settings: 50 startups, cache 24h                            │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  🔍 STEP 1: Find Top 50 Startups                               │
│                                                                 │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐       │
│  │ Check Cache  │   │ Crunchbase   │   │ Y Combinator │       │
│  │ (24h fresh)  │ → │ API          │ → │ Data         │       │
│  └──────────────┘   └──────────────┘   └──────────────┘       │
│         │                   │                   │              │
│         └───────────────────┼───────────────────┘              │
│                             ▼                                  │
│                    ┌──────────────────┐                        │
│                    │ Public Database  │                        │
│                    │ (Fallback)       │                        │
│                    │ • Airbnb         │                        │
│                    │ • Stripe         │                        │
│                    │ • Notion, etc.   │                        │
│                    └──────────────────┘                        │
│                                                                 │
│  Output: 50 startups with name, website, revenue, description  │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  💼 STEP 2: Scrape Jobs (For Each Startup)                     │
│                                                                 │
│  For each of 50 startups:                                      │
│                                                                 │
│  1. Find Careers Page                                          │
│     • Try: /careers, /jobs, /about/careers                     │
│     • Parse homepage for careers links                         │
│                                                                 │
│  2. Detect ATS Platform                                        │
│     ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│     │ Lever.co │ │Greenhouse│ │  Ashby   │ │ Workable │       │
│     └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
│          │            │            │            │              │
│          └────────────┼────────────┼────────────┘              │
│                       ▼            ▼                           │
│              Platform-Specific   Generic                       │
│              Scraper             Scraper                       │
│                                                                 │
│  3. Extract Job Data                                           │
│     • Title: "Senior Software Engineer"                        │
│     • Location: "San Francisco, CA"                            │
│     • URL: Direct apply link                                   │
│                                                                 │
│  4. Wait 1 second (rate limiting)                              │
│                                                                 │
│  Output: ~403 jobs from 32 companies                           │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  📧 STEP 3: Send Email Report                                   │
│                                                                 │
│  1. Format Data                                                │
│     ┌────────────────┐    ┌────────────────┐                  │
│     │  HTML Version  │    │  Text Version  │                  │
│     │  • Styled      │    │  • Plain text  │                  │
│     │  • Colors      │    │  • Fallback    │                  │
│     │  • Links       │    │                │                  │
│     └────────────────┘    └────────────────┘                  │
│                                                                 │
│  2. Send via Gmail SMTP                                        │
│     • To: Ellegentic@gmail.com                                 │
│     • From: Your configured email                              │
│     • Subject: "Daily Startup Job Report - Aug 7, 2026"        │
│                                                                 │
│  3. Success Handling                                           │
│     ✅ Email sent → Log success                                │
│     ❌ Email failed → Save to file in reports/                 │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  📬 YOU RECEIVE EMAIL                                           │
│                                                                 │
│  Subject: Daily Startup Job Report - August 7, 2026            │
│                                                                 │
│  ╔═══════════════════════════════════════════════════════════╗ │
│  ║ 🚀 Daily Startup Job Report                               ║ │
│  ║                                                            ║ │
│  ║ Date: Friday, August 7, 2026                              ║ │
│  ║ Total: 403 jobs across 32 companies                       ║ │
│  ╠═══════════════════════════════════════════════════════════╣ │
│  ║                                                            ║ │
│  ║ ▶ Stripe                                                  ║ │
│  ║   Payment processing platform                             ║ │
│  ║   Revenue: $14B+ | Website →                              ║ │
│  ║                                                            ║ │
│  ║   • Senior Software Engineer - San Francisco              ║ │
│  ║     [Apply Now →]                                         ║ │
│  ║                                                            ║ │
│  ║   • Product Manager - Remote                              ║ │
│  ║     [Apply Now →]                                         ║ │
│  ║                                                            ║ │
│  ║   ... (38 more jobs)                                      ║ │
│  ║                                                            ║ │
│  ║ ▶ Notion                                                  ║ │
│  ║   ... (40 jobs)                                           ║ │
│  ║                                                            ║ │
│  ║ ... (30 more companies)                                   ║ │
│  ║                                                            ║ │
│  ╚═══════════════════════════════════════════════════════════╝ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘


## File Structure

```
workspace/
│
├── 📄 README.md                   # Original AI course content
├── 📄 QUICKSTART.md               # 1-minute setup guide
├── 📄 SETUP_INSTRUCTIONS.md       # Detailed documentation
├── 📄 PROJECT_SUMMARY.md          # This summary
├── 📄 .env.example                # Email config template
├── 📄 .gitignore                  # Protect sensitive data
│
├── 🔧 setup.sh                    # Automated setup script
├── 🔧 run_agent.sh                # Quick runner (used by cron)
├── 🔧 test.py                     # Test suite
│
└── 📁 startup_job_agent/          # Main application
    │
    ├── 🐍 main.py                 # Orchestration (RUN THIS)
    ├── 🐍 startup_finder.py       # Find top startups
    ├── 🐍 job_scraper.py          # Scrape job postings
    ├── 🐍 email_sender.py         # Send email reports
    ├── 🐍 config.py               # Configuration
    ├── 📄 requirements.txt        # Dependencies
    │
    ├── 📁 cache/                  # Cached startup data
    │   └── startups_cache.json    # 24h fresh data
    │
    ├── 📁 reports/                # Saved reports
    │   └── job_report_*.txt       # Backup when email fails
    │
    └── 📁 logs/                   # Execution logs
        └── cron.log               # Daily run logs
```

## Setup Steps (Visual)

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: Clone & Checkout                                        │
│ $ git checkout cursor/startup-job-search-agent-6589            │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Run Setup Script                                        │
│ $ ./setup.sh                                                    │
│                                                                 │
│ This will:                                                      │
│ ✓ Install Python dependencies                                  │
│ ✓ Create .env template                                         │
│ ✓ Set up cron job for 6 AM                                     │
│ ✓ Make scripts executable                                      │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Configure Email                                         │
│                                                                 │
│ Edit: startup_job_agent/.env                                   │
│                                                                 │
│ SENDER_EMAIL=your-email@gmail.com                              │
│ EMAIL_PASSWORD=xxxx xxxx xxxx xxxx  ← App Password!            │
│ RECIPIENT_EMAIL=Ellegentic@gmail.com                           │
│                                                                 │
│ Get App Password:                                              │
│ https://myaccount.google.com/apppasswords                      │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Test It!                                               │
│ $ ./run_agent.sh                                               │
│                                                                 │
│ Expected output:                                               │
│ ✓ Found 50 startups                                            │
│ ✓ Scraped 403 jobs from 32 companies                           │
│ ✓ Email sent to Ellegentic@gmail.com                           │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│ ✅ DONE! You'll receive daily emails at 6 AM                   │
└─────────────────────────────────────────────────────────────────┘
```

## Example Email Preview

```html
┌───────────────────────────────────────────────────────────┐
│ From: your-email@gmail.com                                │
│ To: Ellegentic@gmail.com                                  │
│ Subject: Daily Startup Job Report - August 7, 2026        │
└───────────────────────────────────────────────────────────┘

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ 🚀 Daily Startup Job Report                              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

📊 SUMMARY
Date: Friday, August 7, 2026
Total Opportunities: 403 jobs across 32 companies

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏢 Stripe
Payment processing platform
Revenue: $14B+ | 🌐 stripe.com

📋 40 Open Positions:

┌─────────────────────────────────────────────────────────┐
│ Senior Software Engineer                                │
│ 📍 San Francisco, CA                                    │
│ 🔗 View Job → [Apply Now]                              │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ Product Manager - Payments                              │
│ 📍 Remote                                               │
│ 🔗 View Job → [Apply Now]                              │
└─────────────────────────────────────────────────────────┘

... and 38 more positions

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏢 Notion
Workspace productivity
Revenue: $100M+ | 🌐 notion.so

📋 40 Open Positions:

... (similar format)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

... 30 more companies ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This report was automatically generated by your
Startup Job Search Agent.

Delivered daily at 6:00 AM
```

## Monitoring Dashboard (Terminal)

```bash
# Check if cron job is set up
$ crontab -l
0 6 * * * /workspace/run_agent.sh

# View recent execution log
$ tail -20 startup_job_agent/logs/cron.log
======================================================================
Startup Job Search Agent - 2026-08-07 06:00:01
======================================================================
Step 1: Finding top revenue-generating startups...
✓ Found 50 startups
Step 2: Scraping job postings...
✓ Total jobs found: 403 across 32 companies
Step 3: Sending email report...
✓ Email sent successfully to Ellegentic@gmail.com
======================================================================

# Check cached startup data
$ ls -lh startup_job_agent/cache/
-rw-r--r-- 1 user user 12K Aug 7 06:00 startups_cache.json

# View most recent report (if email failed)
$ ls -lh startup_job_agent/reports/
-rw-r--r-- 1 user user 63K Aug 7 06:03 job_report_20260807_060301.txt
```

## Key Features Visualization

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  🔍 Startup Discovery                                           │
│  ├─ Crunchbase API integration                                 │
│  ├─ Y Combinator public data                                   │
│  ├─ Curated database of 50+ companies                          │
│  ├─ Revenue verification                                       │
│  └─ 24-hour smart caching                                      │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  💼 Job Scraping                                                │
│  ├─ Multi-platform support                                     │
│  │  ├─ Lever.co                                                │
│  │  ├─ Greenhouse.io                                           │
│  │  ├─ Ashby                                                   │
│  │  └─ Workable                                                │
│  ├─ Generic fallback scraper                                   │
│  ├─ Rate limiting (1 req/sec)                                  │
│  └─ Error handling & retry logic                               │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📧 Email Delivery                                              │
│  ├─ Beautiful HTML formatting                                  │
│  ├─ Plain text fallback                                        │
│  ├─ Gmail SMTP integration                                     │
│  ├─ Direct apply links                                         │
│  └─ File backup on failure                                     │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ⏰ Automation                                                  │
│  ├─ Cron-based scheduling                                      │
│  ├─ Daily execution at 6 AM                                    │
│  ├─ Automatic logging                                          │
│  └─ Zero maintenance required                                  │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🔒 Security & Privacy                                          │
│  ├─ Local credential storage                                   │
│  ├─ Git-ignored sensitive files                                │
│  ├─ No third-party data sharing                                │
│  ├─ Respects robots.txt                                        │
│  └─ Rate limiting & ethical scraping                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Quick Reference Commands

```bash
# Setup (one-time)
./setup.sh

# Run manually
./run_agent.sh

# Run tests
python3 test.py

# View cron schedule
crontab -l

# Edit cron schedule
crontab -e

# Check logs
tail -f startup_job_agent/logs/cron.log

# View reports
ls -lh startup_job_agent/reports/
cat startup_job_agent/reports/job_report_*.txt

# Check cache
cat startup_job_agent/cache/startups_cache.json

# Force refresh (delete cache)
rm startup_job_agent/cache/startups_cache.json
```

## Support Checklist

Before asking for help, verify:

```
[ ] Python 3.7+ installed
[ ] Dependencies installed (pip3 install -r requirements.txt)
[ ] .env file created with credentials
[ ] Using Gmail App Password (not regular password)
[ ] 2-factor authentication enabled on Gmail
[ ] Cron job scheduled (crontab -l)
[ ] Test run successful (./run_agent.sh)
[ ] Checked spam folder
[ ] Reviewed logs (logs/cron.log)
```

---

**Project URL**: https://github.com/elnaaz/AI-Crash-Course/pull/1
**Setup Time**: < 5 minutes
**Daily Value**: 403+ job opportunities from top startups
