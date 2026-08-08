# Monthly Conference Research - Quick Guide

## Overview

In addition to the daily job search, the agent now performs **monthly conference research** that tracks startup involvement at major AI/ML/HCI conferences.

## Conferences Tracked

- **NeurIPS** - Neural Information Processing Systems
- **ICML** - International Conference on Machine Learning
- **ICLR** - International Conference on Learning Representations
- **ACL** - Association for Computational Linguistics
- **CHI** - Conference on Human Factors in Computing Systems
- **RecSys** - ACM Conference on Recommender Systems

## What It Finds

For each of the 50 tracked startups, the agent searches for:

### 📄 Papers & Publications
- Published papers at conferences
- Author names from the company
- Citation counts
- Paper abstracts and links
- ArXiv preprints

### 🎤 Speakers & Presenters
- Keynote speakers
- Tutorial presenters
- Panel participants
- Workshop organizers

### 🏢 Sponsorships & Booths
- Conference sponsors
- Exhibition booths
- Platinum/Gold/Silver tier sponsors

### 👥 Attendees
- Company employees who attended
- LinkedIn posts during conferences
- Conference badge photos
- Networking activity

### 🐦 Twitter Activity
- Company tweets about conferences
- Employee posts with conference hashtags
- Live-tweeting during events
- Post-conference summaries

## Schedule

The conference research runs **on the 1st of each month at 6:00 AM**, giving you a comprehensive update on recent conference activity.

## Setup

The monthly research is automatically configured when you run `./setup.sh`. It adds a cron job:

```bash
# Monthly conference research (1st of month at 6 AM)
0 6 1 * * /path/to/run_monthly_conference.sh
```

## Manual Run

To run the conference research anytime:

```bash
./run_monthly_conference.sh
```

Or directly:

```bash
cd startup_job_agent
python3 monthly_conference_research.py
```

## Email Report Format

You'll receive a comprehensive HTML email with:

```
┌────────────────────────────────────────────────┐
│ 📚 Monthly Conference Research Report          │
│ Tracking startup presence at major conferences │
└────────────────────────────────────────────────┘

📊 SUMMARY
─────────────────────────────────────────────────
• 50 Companies Researched
• 12 Companies with Conference Activity
• 45 Papers Found
• 8 Speakers/Presenters
• 5 Sponsors/Exhibitors

🏆 MOST ACTIVE COMPANIES
─────────────────────────────────────────────────
1. OpenAI: 8 papers at NeurIPS, ICML
2. Anthropic: 6 papers at ICML, ICLR
3. Databricks: 5 papers at NeurIPS

🏢 COMPANY DETAILS
─────────────────────────────────────────────────

OpenAI
Website: https://openai.com
Active at: NeurIPS, ICML

  NeurIPS - 5 Papers:
  
  1. "Scaling Laws for Neural Language Models"
     Authors: Kaplan et al.
     Year: 2020 | Citations: 2,450
     [View Paper →]
  
  2. "Language Models are Few-Shot Learners"
     Authors: Brown et al.
     Year: 2020 | Citations: 8,900
     [View Paper →]
  
  ... (3 more papers)
  
  ✓ Sponsor/Exhibitor at NeurIPS
  
  🐦 Twitter Research:
  • Search for NeurIPS tweets: [Twitter Link →]
  • Search for ICML tweets: [Twitter Link →]

─────────────────────────────────────────────────
... (11 more companies)

📊 ACTIVITY BY CONFERENCE
─────────────────────────────────────────────────

NeurIPS - Neural Information Processing Systems
  Companies: 8 | Papers: 18 | Speakers: 3

ICML - International Conference on Machine Learning
  Companies: 6 | Papers: 15 | Speakers: 2

... (4 more conferences)
```

## What Gets Saved

When email isn't configured or fails, reports are saved to:

```
startup_job_agent/reports/
├── conference_report_202608.json  # JSON data
└── conference_report_202608.txt   # Text report
```

## API Integrations

The conference research uses:

### Semantic Scholar API
- Paper search and metadata
- Author information
- Citation counts
- **Free, no API key required**

### ArXiv API
- Preprint search
- Recent submissions
- **Free, no API key required**

### Optional APIs (Enhanced Results)

Add these to your `.env` for better data:

```bash
# Twitter/X API for social media research
TWITTER_BEARER_TOKEN=your-token-here

# Optional: Crunchbase for company data
CRUNCHBASE_API_KEY=your-key-here
```

Without these keys, the agent provides manual search links you can follow.

## Example Output

After running, you'll see:

```
======================================================================
Monthly Conference Research - 2026-08-01 06:00:00
======================================================================

Step 1: Loading startup list...
✓ Loaded 50 startups

Step 2: Researching conference activity...
Conferences: NeurIPS, ICML, ICLR, ACL, CHI, RecSys

[1/50] Researching OpenAI...
  ✓ Found 8 papers
  ✓ Active at: NeurIPS, ICML

[2/50] Researching Anthropic...
  ✓ Found 6 papers
  ✓ Active at: ICML, ICLR

... (48 more companies)

✓ Research completed

Step 3: Generating summary report...
✓ Summary:
  - Companies with activity: 12/50
  - Total papers found: 45
  - Total speakers: 8
  - Total sponsors: 5

Step 4: Sending email report...
✓ Email sent successfully to Ellegentic@gmail.com

======================================================================
Monthly conference research completed!
======================================================================
```

## Logs

Monthly execution logs are saved to:

```bash
startup_job_agent/logs/conference_cron.log
```

View logs:

```bash
tail -f startup_job_agent/logs/conference_cron.log
```

## Customization

Edit `startup_job_agent/conference_researcher.py` to:

- Add more conferences
- Adjust search criteria
- Modify paper limits
- Change citation thresholds
- Add custom data sources

Example - Adding a new conference:

```python
CONFERENCES = {
    'neurips': {...},
    'icml': {...},
    # Add new conference:
    'cvpr': {
        'name': 'CVPR',
        'full_name': 'Computer Vision and Pattern Recognition',
        'domains': ['cvpr2024.thecvf.com'],
        'typical_months': [6]
    }
}
```

## Cron Job Management

View scheduled jobs:

```bash
crontab -l
```

Expected output:

```bash
# Daily job search at 6 AM
0 6 * * * /workspace/startup_job_agent/run_agent.sh

# Monthly conference research (1st of month at 6 AM)
0 6 1 * * /workspace/run_monthly_conference.sh
```

Edit schedule:

```bash
crontab -e
```

## Troubleshooting

### No Papers Found

This is normal - not all companies publish at conferences. The report will show companies with activity only.

### API Rate Limits

Semantic Scholar and ArXiv are free but rate-limited:
- 100 requests per 5 minutes (Semantic Scholar)
- Unlimited but throttled (ArXiv)

The agent includes delays to respect these limits.

### Twitter Links Not Working

Without the Twitter API, the agent provides manual search links. You can:
1. Click the provided links
2. Run searches manually on Twitter/X
3. Add `TWITTER_BEARER_TOKEN` to `.env` for automated search

### Missing Attendees

Attendee information requires:
- LinkedIn API (restricted)
- Conference attendee lists (rarely public)
- Manual research via social media

The agent provides search queries you can run manually.

## Benefits

### Stay Informed
- Track which startups are active in research
- Identify cutting-edge companies
- See who's investing in R&D

### Job Search Intelligence
- Research-focused companies often have better engineering culture
- Conference sponsors are usually hiring
- Paper authors are potential colleagues

### Network Building
- Find company employees at conferences
- Identify speakers and researchers
- Connect on LinkedIn or Twitter

---

**Next Steps:**

1. ✅ Setup is already done via `./setup.sh`
2. 📧 You'll receive your first report on the 1st of next month
3. 🔍 Or run manually now: `./run_monthly_conference.sh`

**Conferences tracked:** NeurIPS • ICML • ICLR • ACL • CHI • RecSys
