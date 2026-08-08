#!/usr/bin/env python3
"""
Monthly Conference Research Script
Searches for startup involvement in major AI/ML/HCI conferences
"""
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from startup_finder import StartupFinder
from conference_researcher import ConferenceResearcher, generate_conference_report
from conference_email_sender import ConferenceEmailSender


def main():
    """Main execution function for monthly conference research"""
    print(f"\n{'='*70}")
    print(f"Monthly Conference Research - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")
    
    # Step 1: Get list of startups
    print("Step 1: Loading startup list...")
    finder = StartupFinder()
    startups = finder.get_top_startups()
    print(f"✓ Loaded {len(startups)} startups\n")
    
    # Step 2: Research each startup's conference involvement
    print("Step 2: Researching conference activity...")
    print("Conferences: NeurIPS, ICML, ICLR, ACL, CHI, RecSys\n")
    
    researcher = ConferenceResearcher()
    companies_data = []
    
    for idx, startup in enumerate(startups, 1):
        print(f"[{idx}/{len(startups)}] Researching {startup['name']}...")
        try:
            result = researcher.research_company(startup)
            companies_data.append(result)
            
            # Print quick summary
            if result['summary']['total_papers'] > 0:
                print(f"  ✓ Found {result['summary']['total_papers']} papers")
            if result['summary']['conferences_attended']:
                print(f"  ✓ Active at: {', '.join(result['summary']['conferences_attended'])}")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    print(f"\n✓ Research completed\n")
    
    # Step 3: Generate summary report
    print("Step 3: Generating summary report...")
    summary = generate_conference_report(companies_data)
    
    print(f"✓ Summary:")
    print(f"  - Companies with activity: {summary['companies_with_activity']}/{summary['total_companies']}")
    print(f"  - Total papers found: {summary['total_papers']}")
    print(f"  - Total speakers: {summary['total_speakers']}")
    print(f"  - Total sponsors: {summary['total_sponsors']}\n")
    
    # Step 4: Send email report
    print("Step 4: Sending email report...")
    sender = ConferenceEmailSender()
    
    if not sender.sender or not sender.password:
        print("⚠ Email not configured. Saving report to file instead...\n")
        save_report_to_file(companies_data, summary)
    else:
        success = sender.send_conference_report(companies_data, summary)
        if success:
            print(f"✓ Email sent successfully to {sender.recipient}\n")
        else:
            print("✗ Failed to send email. Saving to file...\n")
            save_report_to_file(companies_data, summary)
    
    print(f"{'='*70}")
    print("Monthly conference research completed!")
    print(f"{'='*70}\n")


def save_report_to_file(companies_data, summary):
    """Save conference report to file"""
    import json
    
    output_dir = os.path.join(os.path.dirname(__file__), 'reports')
    os.makedirs(output_dir, exist_ok=True)
    
    # Save JSON data
    json_file = f"conference_report_{datetime.now().strftime('%Y%m')}.json"
    json_path = os.path.join(output_dir, json_file)
    
    with open(json_path, 'w') as f:
        json.dump({
            'summary': summary,
            'companies': companies_data
        }, f, indent=2)
    
    print(f"✓ JSON report saved to: {json_path}")
    
    # Save text report
    text_file = f"conference_report_{datetime.now().strftime('%Y%m')}.txt"
    text_path = os.path.join(output_dir, text_file)
    
    with open(text_path, 'w') as f:
        f.write(f"MONTHLY CONFERENCE RESEARCH REPORT\n")
        f.write(f"{datetime.now().strftime('%B %Y')}\n")
        f.write(f"{'='*70}\n\n")
        
        f.write(f"SUMMARY\n")
        f.write(f"{'='*70}\n")
        f.write(f"Companies Researched: {summary['total_companies']}\n")
        f.write(f"Companies with Activity: {summary['companies_with_activity']}\n")
        f.write(f"Total Papers: {summary['total_papers']}\n")
        f.write(f"Total Speakers: {summary['total_speakers']}\n")
        f.write(f"Total Sponsors: {summary['total_sponsors']}\n\n")
        
        f.write(f"TOP ACTIVE COMPANIES\n")
        f.write(f"{'='*70}\n")
        for idx, company in enumerate(summary['top_active_companies'][:10], 1):
            f.write(f"{idx}. {company['name']}: {company['papers']} papers\n")
        
        f.write(f"\n{'='*70}\n")
        f.write(f"COMPANY DETAILS\n")
        f.write(f"{'='*70}\n\n")
        
        for company_data in companies_data:
            if not company_data.get('conferences'):
                continue
            
            f.write(f"\n{company_data['company']}\n")
            f.write(f"{'-'*70}\n")
            
            for conf_id, conf_data in company_data.get('conferences', {}).items():
                if conf_data.get('papers'):
                    f.write(f"\n{conf_data['name']} - {len(conf_data['papers'])} Papers:\n")
                    for paper in conf_data['papers'][:5]:
                        f.write(f"  • {paper['title']}\n")
                        f.write(f"    {', '.join(paper['authors'][:5])}\n")
                        f.write(f"    {paper['url']}\n")
    
    print(f"✓ Text report saved to: {text_path}")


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
