#!/usr/bin/env python3
"""
Test script to verify the job search agent is working correctly
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'startup_job_agent'))

print("="*70)
print("Startup Job Search Agent - Test Script")
print("="*70)
print()

# Test 1: Check Python version
print("Test 1: Checking Python version...")
if sys.version_info >= (3, 7):
    print(f"  ✓ Python {sys.version_info.major}.{sys.version_info.minor} (OK)")
else:
    print(f"  ✗ Python {sys.version_info.major}.{sys.version_info.minor} (Need 3.7+)")
    sys.exit(1)

# Test 2: Check dependencies
print("\nTest 2: Checking dependencies...")
dependencies = {
    'requests': 'HTTP requests',
    'bs4': 'HTML parsing (BeautifulSoup)',
    'lxml': 'XML/HTML parser'
}

all_deps_ok = True
for module, description in dependencies.items():
    try:
        __import__(module)
        print(f"  ✓ {module} - {description}")
    except ImportError:
        print(f"  ✗ {module} - {description} (NOT INSTALLED)")
        all_deps_ok = False

if not all_deps_ok:
    print("\n  Run: pip3 install -r startup_job_agent/requirements.txt")
    sys.exit(1)

# Test 3: Check configuration
print("\nTest 3: Checking configuration...")
try:
    from config import get_config, CONFIG
    print("  ✓ Configuration loaded")
    
    # Check email settings
    sender = get_config('email.sender')
    password = get_config('email.password')
    recipient = get_config('email.recipient')
    
    if sender and password:
        print(f"  ✓ Email sender configured: {sender}")
    else:
        print(f"  ⚠ Email not configured (emails will be saved to file)")
    
    print(f"  ✓ Recipient: {recipient}")
    
except Exception as e:
    print(f"  ✗ Configuration error: {e}")
    sys.exit(1)

# Test 4: Test startup finder
print("\nTest 4: Testing startup finder...")
try:
    from startup_finder import StartupFinder
    finder = StartupFinder()
    startups = finder.get_top_startups()
    
    if startups and len(startups) > 0:
        print(f"  ✓ Found {len(startups)} startups")
        print(f"  Sample startups:")
        for startup in startups[:3]:
            print(f"    - {startup['name']}: {startup['website']}")
    else:
        print(f"  ✗ No startups found")
        sys.exit(1)
        
except Exception as e:
    print(f"  ✗ Startup finder error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Test job scraper
print("\nTest 5: Testing job scraper...")
try:
    from job_scraper import JobScraper
    scraper = JobScraper()
    
    # Test with a known startup
    test_startup = startups[0] if startups else {
        'name': 'Test Company',
        'website': 'https://stripe.com',
        'description': 'Test'
    }
    
    print(f"  Testing with: {test_startup['name']}")
    jobs = scraper.scrape_jobs(test_startup)
    
    if jobs:
        print(f"  ✓ Job scraper working ({len(jobs)} jobs found)")
        if jobs:
            print(f"  Sample job: {jobs[0]['title']}")
    else:
        print(f"  ⚠ No jobs found (may be normal if company has no postings)")
        
except Exception as e:
    print(f"  ✗ Job scraper error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 6: Test email sender (without actually sending)
print("\nTest 6: Testing email sender...")
try:
    from email_sender import EmailSender
    sender = EmailSender()
    
    # Create test data
    test_data = [{
        'startup': {
            'name': 'Test Company',
            'website': 'https://example.com',
            'description': 'A test company for verification',
            'revenue_range': '$100M+'
        },
        'jobs': [
            {
                'title': 'Software Engineer',
                'location': 'San Francisco, CA',
                'url': 'https://example.com/jobs/1'
            },
            {
                'title': 'Product Manager',
                'location': 'Remote',
                'url': 'https://example.com/jobs/2'
            }
        ]
    }]
    
    # Generate reports (without sending)
    html = sender._generate_html_report(test_data)
    text = sender._generate_text_report(test_data)
    
    if html and text:
        print(f"  ✓ Email templates generated successfully")
        
        if sender.sender and sender.password:
            print(f"  ✓ Email credentials configured")
            print(f"    Sender: {sender.sender}")
            print(f"    Recipient: {sender.recipient}")
            print(f"  Note: Not sending test email. Run main.py to send.")
        else:
            print(f"  ⚠ Email credentials not configured")
            print(f"    Reports will be saved to file instead.")
    else:
        print(f"  ✗ Email template generation failed")
        sys.exit(1)
        
except Exception as e:
    print(f"  ✗ Email sender error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 7: Check file structure
print("\nTest 7: Checking file structure...")
required_files = [
    'startup_job_agent/config.py',
    'startup_job_agent/startup_finder.py',
    'startup_job_agent/job_scraper.py',
    'startup_job_agent/email_sender.py',
    'startup_job_agent/main.py',
    'startup_job_agent/requirements.txt',
]

all_files_ok = True
for filepath in required_files:
    full_path = os.path.join(os.path.dirname(__file__), filepath)
    if os.path.exists(full_path):
        print(f"  ✓ {filepath}")
    else:
        print(f"  ✗ {filepath} (MISSING)")
        all_files_ok = False

if not all_files_ok:
    sys.exit(1)

# Summary
print("\n" + "="*70)
print("Test Summary")
print("="*70)
print()
print("✓ All tests passed!")
print()
print("Next steps:")
print("  1. Configure email in startup_job_agent/.env")
print("  2. Run: cd startup_job_agent && python3 main.py")
print("  3. Set up cron job for daily execution at 6 AM")
print()
print("To set up cron:")
print("  Run: ./setup.sh")
print()
print("="*70)
