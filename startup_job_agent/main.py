#!/usr/bin/env python3
"""
Main script for Startup Job Search Agent
Orchestrates the daily job search and email sending
"""
import sys
import os
from datetime import datetime
from typing import List, Dict

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from startup_finder import StartupFinder
from job_scraper import JobScraper
from email_sender import EmailSender
from config import get_config


def main():
    """Main execution function"""
    print(f"\n{'='*70}")
    print(f"Startup Job Search Agent - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")
    
    # Step 1: Find top startups
    print("Step 1: Finding top revenue-generating startups...")
    finder = StartupFinder()
    startups = finder.get_top_startups()
    print(f"✓ Found {len(startups)} startups\n")
    
    # Step 2: Scrape jobs from each startup
    print("Step 2: Scraping job postings...")
    scraper = JobScraper()
    startups_with_jobs = []
    total_jobs_found = 0
    
    for idx, startup in enumerate(startups, 1):
        print(f"  [{idx}/{len(startups)}] Scraping {startup['name']}...", end=' ')
        try:
            jobs = scraper.scrape_jobs(startup)
            if jobs:
                startups_with_jobs.append({
                    'startup': startup,
                    'jobs': jobs
                })
                total_jobs_found += len(jobs)
                print(f"✓ {len(jobs)} jobs found")
            else:
                print("⊘ No jobs found")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    print(f"\n✓ Total jobs found: {total_jobs_found} across {len(startups_with_jobs)} companies\n")
    
    # Step 3: Send email report
    print("Step 3: Sending email report...")
    sender = EmailSender()
    
    # Check if email is configured
    if not sender.sender or not sender.password:
        print("⚠ Email not configured. Please set environment variables:")
        print("  - SENDER_EMAIL: Your Gmail address")
        print("  - EMAIL_PASSWORD: Your Gmail app password")
        print("\nSaving report to file instead...")
        save_report_to_file(startups_with_jobs)
    else:
        success = sender.send_report(startups_with_jobs)
        if success:
            print(f"✓ Email sent successfully to {get_config('email.recipient')}")
        else:
            print("✗ Failed to send email")
            save_report_to_file(startups_with_jobs)
    
    print(f"\n{'='*70}")
    print("Job search completed!")
    print(f"{'='*70}\n")


def save_report_to_file(startups_with_jobs: List[Dict]):
    """Save report to a file when email can't be sent"""
    output_dir = os.path.join(os.path.dirname(__file__), 'reports')
    os.makedirs(output_dir, exist_ok=True)
    
    filename = f"job_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = os.path.join(output_dir, filename)
    
    total_jobs = sum(len(item['jobs']) for item in startups_with_jobs)
    
    with open(filepath, 'w') as f:
        f.write(f"STARTUP JOB REPORT - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")
        f.write(f"Total: {total_jobs} jobs across {len(startups_with_jobs)} companies\n\n")
        f.write("="*70 + "\n\n")
        
        for item in startups_with_jobs:
            startup = item['startup']
            jobs = item['jobs']
            
            f.write(f"\n{startup['name']}\n")
            f.write(f"{'-'*70}\n")
            f.write(f"Description: {startup.get('description', 'N/A')}\n")
            f.write(f"Revenue: {startup.get('revenue_range', 'N/A')}\n")
            f.write(f"Website: {startup.get('website', 'N/A')}\n")
            f.write(f"\n{len(jobs)} Open Positions:\n\n")
            
            for idx, job in enumerate(jobs, 1):
                f.write(f"{idx}. {job['title']}\n")
                f.write(f"   Location: {job.get('location', 'Not specified')}\n")
                f.write(f"   URL: {job['url']}\n\n")
    
    print(f"✓ Report saved to: {filepath}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nScript interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
