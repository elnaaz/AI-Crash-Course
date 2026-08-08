"""
Module to send monthly conference research reports
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict
from datetime import datetime
from config import get_config


class ConferenceEmailSender:
    """Send formatted monthly conference research reports"""
    
    def __init__(self):
        self.recipient = get_config('email.recipient')
        self.sender = get_config('email.sender')
        self.smtp_server = get_config('email.smtp_server')
        self.smtp_port = get_config('email.smtp_port')
        self.password = get_config('email.password')
    
    def send_conference_report(self, companies_data: List[Dict], summary: Dict) -> bool:
        """Send monthly conference research report"""
        try:
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"Monthly Conference Research Report - {datetime.now().strftime('%B %Y')}"
            msg['From'] = self.sender
            msg['To'] = self.recipient
            
            html_content = self._generate_html_report(companies_data, summary)
            text_content = self._generate_text_report(companies_data, summary)
            
            part1 = MIMEText(text_content, 'plain')
            part2 = MIMEText(html_content, 'html')
            msg.attach(part1)
            msg.attach(part2)
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender, self.password)
                server.send_message(msg)
            
            print(f"Conference report sent successfully to {self.recipient}")
            return True
            
        except Exception as e:
            print(f"Error sending conference report: {e}")
            return False
    
    def _generate_html_report(self, companies_data: List[Dict], summary: Dict) -> str:
        """Generate HTML conference report"""
        
        html = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                h1 {{
                    color: #7c3aed;
                    border-bottom: 3px solid #7c3aed;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #5b21b6;
                    margin-top: 30px;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    border-radius: 12px;
                    margin-bottom: 30px;
                }}
                .summary {{
                    background: #f5f3ff;
                    padding: 20px;
                    border-radius: 8px;
                    margin: 20px 0;
                    border-left: 4px solid #7c3aed;
                }}
                .stat {{
                    display: inline-block;
                    margin: 10px 20px 10px 0;
                    font-size: 1.1em;
                }}
                .stat-number {{
                    font-size: 2em;
                    font-weight: bold;
                    color: #7c3aed;
                }}
                .company {{
                    background: white;
                    border: 1px solid #e5e7eb;
                    border-left: 4px solid #7c3aed;
                    padding: 20px;
                    margin: 20px 0;
                    border-radius: 8px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                }}
                .company-name {{
                    font-size: 1.3em;
                    font-weight: bold;
                    color: #5b21b6;
                    margin-bottom: 10px;
                }}
                .conference-badge {{
                    display: inline-block;
                    background: #7c3aed;
                    color: white;
                    padding: 4px 12px;
                    border-radius: 12px;
                    margin: 5px 5px 5px 0;
                    font-size: 0.9em;
                }}
                .paper {{
                    background: #faf9f6;
                    padding: 15px;
                    margin: 10px 0;
                    border-left: 3px solid #d8b4fe;
                    border-radius: 4px;
                }}
                .paper-title {{
                    font-weight: 600;
                    color: #1f2937;
                    margin-bottom: 5px;
                }}
                .paper-authors {{
                    color: #6b7280;
                    font-size: 0.95em;
                    margin-bottom: 5px;
                }}
                .twitter-section {{
                    background: #e0f2fe;
                    padding: 15px;
                    border-radius: 8px;
                    margin: 15px 0;
                }}
                .conference-section {{
                    background: #fef3c7;
                    padding: 15px;
                    border-radius: 8px;
                    margin: 15px 0;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #e5e7eb;
                    color: #6b7280;
                    font-size: 0.9em;
                    text-align: center;
                }}
                .no-activity {{
                    color: #9ca3af;
                    font-style: italic;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1 style="color: white; border: none; margin: 0;">📚 Monthly Conference Research Report</h1>
                <p style="margin: 10px 0 0 0; font-size: 1.1em;">
                    Tracking startup presence at major AI/ML/HCI conferences
                </p>
            </div>
            
            <div class="summary">
                <h2 style="margin-top: 0;">📊 Summary</h2>
                <p><strong>Research Period:</strong> {datetime.now().strftime('%B %Y')}</p>
                <p><strong>Date Generated:</strong> {summary.get('research_date', '')}</p>
                
                <div class="stat">
                    <div class="stat-number">{summary.get('total_companies', 0)}</div>
                    <div>Companies Researched</div>
                </div>
                
                <div class="stat">
                    <div class="stat-number">{summary.get('companies_with_activity', 0)}</div>
                    <div>With Conference Activity</div>
                </div>
                
                <div class="stat">
                    <div class="stat-number">{summary.get('total_papers', 0)}</div>
                    <div>Papers Found</div>
                </div>
                
                <div class="stat">
                    <div class="stat-number">{summary.get('total_speakers', 0)}</div>
                    <div>Speakers/Presenters</div>
                </div>
            </div>
            
            <h2>🏆 Most Active Companies</h2>
        """
        
        # Add top active companies
        for company in summary.get('top_active_companies', [])[:10]:
            if company['papers'] > 0:
                html += f"""
                <div style="padding: 10px; margin: 10px 0; background: #f9fafb; border-radius: 4px;">
                    <strong>{company['name']}</strong>: {company['papers']} papers
                    {' at ' + ', '.join(company['conferences']) if company['conferences'] else ''}
                </div>
                """
        
        html += "<h2>🏢 Company Details</h2>"
        
        # Add detailed company information
        for company_data in companies_data:
            if not company_data.get('conferences') and not company_data.get('twitter_activity'):
                continue
            
            html += f"""
            <div class="company">
                <div class="company-name">{company_data['company']}</div>
                <p><a href="{company_data['website']}" target="_blank">{company_data['website']}</a></p>
            """
            
            # Add conference badges
            if company_data['summary']['conferences_attended']:
                html += "<div>"
                for conf in company_data['summary']['conferences_attended']:
                    html += f'<span class="conference-badge">{conf}</span>'
                html += "</div>"
            
            # Add papers
            for conf_id, conf_data in company_data.get('conferences', {}).items():
                if conf_data.get('papers'):
                    html += f"""
                    <div class="conference-section">
                        <h3>{conf_data['name']} - {len(conf_data['papers'])} Papers</h3>
                    """
                    
                    for paper in conf_data['papers'][:5]:
                        html += f"""
                        <div class="paper">
                            <div class="paper-title">{paper['title']}</div>
                            <div class="paper-authors">
                                👥 {', '.join(paper['authors'][:5])}
                                {' (+' + str(len(paper['authors']) - 5) + ' more)' if len(paper['authors']) > 5 else ''}
                            </div>
                            <div style="font-size: 0.9em; color: #6b7280;">
                                📅 {paper['year']} | 
                                📊 {paper['citations']} citations |
                                <a href="{paper['url']}" target="_blank">View Paper</a>
                            </div>
                        </div>
                        """
                    
                    if len(conf_data['papers']) > 5:
                        html += f"<p><em>...and {len(conf_data['papers']) - 5} more papers</em></p>"
                    
                    html += "</div>"
                
                # Add sponsorship info
                if conf_data.get('is_sponsor'):
                    html += f"""
                    <div style="background: #dcfce7; padding: 10px; border-radius: 4px; margin: 10px 0;">
                        ✅ <strong>Sponsor/Exhibitor</strong> at {conf_data['name']}
                    </div>
                    """
            
            # Add Twitter activity
            if company_data.get('twitter_activity'):
                html += """
                <div class="twitter-section">
                    <h3>🐦 Twitter Research</h3>
                    <p>Use these searches to find company activity:</p>
                """
                
                for tweet_info in company_data['twitter_activity'][:6]:
                    html += f"""
                    <div style="margin: 10px 0;">
                        <strong>{tweet_info['conference']}</strong><br>
                        <a href="{tweet_info['manual_search_url']}" target="_blank">
                            Search on Twitter →
                        </a>
                    </div>
                    """
                
                html += "</div>"
            
            html += "</div>"
        
        # Add conference breakdown
        html += """
        <h2>📊 Activity by Conference</h2>
        <div class="summary">
        """
        
        for conf_id, conf_data in summary.get('by_conference', {}).items():
            from conference_researcher import ConferenceResearcher
            conf_info = ConferenceResearcher.CONFERENCES.get(conf_id, {})
            
            html += f"""
            <div style="margin: 15px 0; padding: 10px; background: white; border-radius: 4px;">
                <strong>{conf_info.get('name', conf_id.upper())}</strong>
                ({conf_info.get('full_name', '')})<br>
                Companies: {conf_data['companies']} | 
                Papers: {conf_data['papers']} |
                Speakers: {conf_data['speakers']}
            </div>
            """
        
        html += "</div>"
        
        html += """
            <div class="footer">
                <p>This monthly conference research report tracks startup involvement at:</p>
                <p><strong>NeurIPS • ICML • ICLR • ACL • CHI • RecSys</strong></p>
                <p>Generated automatically on the 1st of each month</p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def _generate_text_report(self, companies_data: List[Dict], summary: Dict) -> str:
        """Generate plain text conference report"""
        
        text = f"""
MONTHLY CONFERENCE RESEARCH REPORT
{datetime.now().strftime('%B %Y')}
{'='*70}

SUMMARY
{'='*70}
Research Date: {summary.get('research_date', '')}
Companies Researched: {summary.get('total_companies', 0)}
Companies with Activity: {summary.get('companies_with_activity', 0)}
Total Papers Found: {summary.get('total_papers', 0)}
Total Speakers: {summary.get('total_speakers', 0)}
Total Sponsors: {summary.get('total_sponsors', 0)}

{'='*70}
MOST ACTIVE COMPANIES
{'='*70}

"""
        
        for idx, company in enumerate(summary.get('top_active_companies', [])[:10], 1):
            text += f"{idx}. {company['name']}: {company['papers']} papers"
            if company['conferences']:
                text += f" at {', '.join(company['conferences'])}"
            text += "\n"
        
        text += f"\n{'='*70}\n"
        text += "COMPANY DETAILS\n"
        text += f"{'='*70}\n\n"
        
        for company_data in companies_data:
            if not company_data.get('conferences') and not company_data.get('twitter_activity'):
                continue
            
            text += f"\n{company_data['company']}\n"
            text += f"{'-'*70}\n"
            text += f"Website: {company_data['website']}\n"
            
            if company_data['summary']['conferences_attended']:
                text += f"Conferences: {', '.join(company_data['summary']['conferences_attended'])}\n"
            
            text += "\n"
            
            # Add papers
            for conf_id, conf_data in company_data.get('conferences', {}).items():
                if conf_data.get('papers'):
                    text += f"\n  {conf_data['name']} - {len(conf_data['papers'])} Papers:\n"
                    text += f"  {'-'*68}\n"
                    
                    for idx, paper in enumerate(conf_data['papers'][:5], 1):
                        text += f"\n  {idx}. {paper['title']}\n"
                        text += f"     Authors: {', '.join(paper['authors'][:5])}\n"
                        text += f"     Year: {paper['year']} | Citations: {paper['citations']}\n"
                        text += f"     URL: {paper['url']}\n"
                    
                    if len(conf_data['papers']) > 5:
                        text += f"\n  ...and {len(conf_data['papers']) - 5} more papers\n"
                
                if conf_data.get('is_sponsor'):
                    text += f"\n  ✓ Sponsor/Exhibitor at {conf_data['name']}\n"
            
            # Twitter activity
            if company_data.get('twitter_activity'):
                text += "\n  Twitter Research:\n"
                text += f"  {'-'*68}\n"
                for tweet_info in company_data['twitter_activity'][:6]:
                    text += f"  • {tweet_info['conference']}: {tweet_info['manual_search_url']}\n"
            
            text += "\n"
        
        text += f"\n{'='*70}\n"
        text += "ACTIVITY BY CONFERENCE\n"
        text += f"{'='*70}\n\n"
        
        from conference_researcher import ConferenceResearcher
        for conf_id, conf_data in summary.get('by_conference', {}).items():
            conf_info = ConferenceResearcher.CONFERENCES.get(conf_id, {})
            text += f"{conf_info.get('name', conf_id.upper())} - {conf_info.get('full_name', '')}\n"
            text += f"  Companies: {conf_data['companies']} | Papers: {conf_data['papers']} | Speakers: {conf_data['speakers']}\n\n"
        
        text += f"\n{'='*70}\n"
        text += "Conferences Tracked: NeurIPS, ICML, ICLR, ACL, CHI, RecSys\n"
        text += "Generated automatically on the 1st of each month\n"
        text += f"{'='*70}\n"
        
        return text


if __name__ == '__main__':
    # Test with sample data
    sender = ConferenceEmailSender()
    print("Conference email sender configured")
