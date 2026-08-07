# Quick Start Guide 🚀

## 1-Minute Setup

### Step 1: Get a Gmail App Password

1. Go to [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
2. Select "Mail" and "Other (custom name)"
3. Click "Generate"
4. Copy the 16-character password

### Step 2: Create Environment File

```bash
cd startup_job_agent
cp ../.env.example .env
nano .env  # or use your favorite editor
```

Add your credentials:
```
SENDER_EMAIL=your-email@gmail.com
EMAIL_PASSWORD=xxxx xxxx xxxx xxxx
RECIPIENT_EMAIL=Ellegentic@gmail.com
```

### Step 3: Run Setup

```bash
cd ..
./setup.sh
```

### Step 4: Test It

```bash
./run_agent.sh
```

You should receive an email within a few minutes!

## What Gets Sent

- **Top 50 Startups**: Companies with verified revenue
- **403+ Job Opportunities**: Scraped from career pages and ATS platforms
- **Daily at 6 AM**: Automatic email delivery
- **Beautiful Format**: HTML email with direct apply links

## Supported Companies

The agent currently tracks:
- YC-backed startups (Airbnb, Stripe, Coinbase, etc.)
- High-growth SaaS companies (Notion, Figma, Linear, etc.)
- Enterprise startups (Databricks, Snowflake, etc.)
- Developer tools (Vercel, Supabase, GitLab, etc.)

## Troubleshooting

### Email Not Sending?
1. Make sure you're using an **App Password**, not your Gmail password
2. Enable 2-factor authentication on your Google account
3. Check spam folder

### No Jobs Found?
- This is normal for some companies
- The agent will still email you all available jobs

### Need Help?
Run the test script:
```bash
python3 test.py
```

## Customization

Edit `startup_job_agent/config.py` to:
- Change number of startups (default: 50)
- Add more job platforms
- Adjust cache settings
- Change email format

## Manual Run

To run anytime (not just 6 AM):
```bash
./run_agent.sh
```

Or:
```bash
cd startup_job_agent
python3 main.py
```

## Stop Daily Emails

To disable the daily cron job:
```bash
crontab -e
# Comment out the line with run_agent.sh
```

---

**That's it! You'll receive your first report at 6 AM tomorrow.**
