"""
Module to send email reports
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict
from datetime import datetime
from config import get_config


class EmailSender:
    """Send formatted email reports with job opportunities"""
    
    def __init__(self):
        self.recipient = get_config('email.recipient')
        self.sender = get_config('email.sender')
        self.smtp_server = get_config('email.smtp_server')
        self.smtp_port = get_config('email.smtp_port')
        self.password = get_config('email.password')
    
    def send_report(self, startups_with_jobs: List[Dict]) -> bool:
        """
        Send email report with job opportunities
        startups_with_jobs: List of dicts with 'startup' and 'jobs' keys
        """
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"Daily Startup Job Report - {datetime.now().strftime('%B %d, %Y')}"
            msg['From'] = self.sender
            msg['To'] = self.recipient
            
            # Generate HTML content
            html_content = self._generate_html_report(startups_with_jobs)
            
            # Generate plain text content
            text_content = self._generate_text_report(startups_with_jobs)
            
            # Attach both versions
            part1 = MIMEText(text_content, 'plain')
            part2 = MIMEText(html_content, 'html')
            msg.attach(part1)
            msg.attach(part2)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender, self.password)
                server.send_message(msg)
            
            print(f"Email sent successfully to {self.recipient}")
            return True
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
    
    def _generate_html_report(self, startups_with_jobs: List[Dict]) -> str:
        """Generate HTML email content"""
        total_jobs = sum(len(item['jobs']) for item in startups_with_jobs)
        total_companies = len(startups_with_jobs)
        
        html = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                h1 {{
                    color: #2563eb;
                    border-bottom: 3px solid #2563eb;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #1e40af;
                    margin-top: 30px;
                }}
                .summary {{
                    background: #eff6ff;
                    padding: 15px;
                    border-radius: 8px;
                    margin: 20px 0;
                }}
                .company {{
                    background: #f9fafb;
                    border-left: 4px solid #2563eb;
                    padding: 15px;
                    margin: 20px 0;
                    border-radius: 4px;
                }}
                .company-name {{
                    font-size: 1.2em;
                    font-weight: bold;
                    color: #1e40af;
                    margin-bottom: 5px;
                }}
                .company-info {{
                    color: #6b7280;
                    font-size: 0.9em;
                    margin-bottom: 10px;
                }}
                .job {{
                    background: white;
                    padding: 12px;
                    margin: 10px 0;
                    border-radius: 4px;
                    border: 1px solid #e5e7eb;
                }}
                .job-title {{
                    font-weight: 600;
                    color: #1f2937;
                    font-size: 1.05em;
                }}
                .job-location {{
                    color: #6b7280;
                    font-size: 0.9em;
                    margin: 5px 0;
                }}
                .job-link {{
                    display: inline-block;
                    color: #2563eb;
                    text-decoration: none;
                    margin-top: 5px;
                    font-size: 0.9em;
                }}
                .job-link:hover {{
                    text-decoration: underline;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 1px solid #e5e7eb;
                    color: #6b7280;
                    font-size: 0.9em;
                    text-align: center;
                }}
            </style>
        </head>
        <body>
            <h1>🚀 Daily Startup Job Report</h1>
            <div class="summary">
                <p><strong>Date:</strong> {datetime.now().strftime('%A, %B %d, %Y')}</p>
                <p><strong>Total Opportunities:</strong> {total_jobs} jobs across {total_companies} companies</p>
            </div>
        """
        
        for item in startups_with_jobs:
            startup = item['startup']
            jobs = item['jobs']
            
            if not jobs:
                continue
            
            html += f"""
            <div class="company">
                <div class="company-name">{startup['name']}</div>
                <div class="company-info">
                    {startup.get('description', 'N/A')}<br>
                    Revenue: {startup.get('revenue_range', 'N/A')} | 
                    <a href="{startup.get('website', '#')}" target="_blank">Website</a>
                </div>
                <div class="jobs-count"><strong>{len(jobs)} open positions:</strong></div>
            """
            
            for job in jobs[:15]:
                html += f"""
                <div class="job">
                    <div class="job-title">{job['title']}</div>
                    <div class="job-location">📍 {job.get('location', 'Not specified')}</div>
                    <a href="{job['url']}" class="job-link" target="_blank">View Job →</a>
                </div>
                """
            
            if len(jobs) > 15:
                html += f"<p><em>...and {len(jobs) - 15} more positions</em></p>"
            
            html += "</div>"
        
        html += """
            <div class="footer">
                <p>This report was automatically generated by your Startup Job Search Agent.</p>
                <p>Delivered daily at 6:00 AM</p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def _generate_text_report(self, startups_with_jobs: List[Dict]) -> str:
        """Generate plain text email content"""
        total_jobs = sum(len(item['jobs']) for item in startups_with_jobs)
        total_companies = len(startups_with_jobs)
        
        text = f"""
DAILY STARTUP JOB REPORT
{datetime.now().strftime('%A, %B %d, %Y')}

{'='*60}
SUMMARY
{'='*60}
Total Opportunities: {total_jobs} jobs across {total_companies} companies

{'='*60}
JOB OPPORTUNITIES
{'='*60}

"""
        
        for item in startups_with_jobs:
            startup = item['startup']
            jobs = item['jobs']
            
            if not jobs:
                continue
            
            text += f"\n{startup['name']}\n"
            text += f"{'-'*60}\n"
            text += f"{startup.get('description', 'N/A')}\n"
            text += f"Revenue: {startup.get('revenue_range', 'N/A')}\n"
            text += f"Website: {startup.get('website', 'N/A')}\n"
            text += f"\n{len(jobs)} Open Positions:\n\n"
            
            for idx, job in enumerate(jobs[:15], 1):
                text += f"{idx}. {job['title']}\n"
                text += f"   Location: {job.get('location', 'Not specified')}\n"
                text += f"   Apply: {job['url']}\n\n"
            
            if len(jobs) > 15:
                text += f"...and {len(jobs) - 15} more positions\n"
            
            text += "\n"
        
        text += f"""
{'='*60}
This report was automatically generated by your Startup Job Search Agent.
Delivered daily at 6:00 AM
{'='*60}
"""
        
        return text


if __name__ == '__main__':
    sender = EmailSender()
    test_data = [{
        'startup': {
            'name': 'Test Company',
            'website': 'https://example.com',
            'description': 'A test company',
            'revenue_range': '$100M+'
        },
        'jobs': [
            {
                'title': 'Software Engineer',
                'location': 'San Francisco, CA',
                'url': 'https://example.com/jobs/1'
            }
        ]
    }]
    # sender.send_report(test_data)
    print("Email sender configured (test data created)")
