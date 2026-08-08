"""
Module to scrape job postings from startup websites
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import re
from urllib.parse import urljoin, urlparse
import time
from config import get_config


class JobScraper:
    """Scrape job postings from various career pages"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.job_sources = get_config('search.job_sources', [])
    
    def scrape_jobs(self, startup: Dict) -> List[Dict]:
        """
        Scrape jobs for a given startup
        Returns list of job postings with title, location, url
        """
        jobs = []
        website = startup.get('website', '')
        
        if not website:
            return jobs
        
        # Try to find the careers page
        careers_urls = self._find_careers_pages(website)
        
        for careers_url in careers_urls:
            try:
                # Check if it's a known ATS
                if 'lever.co' in careers_url:
                    jobs.extend(self._scrape_lever(careers_url))
                elif 'greenhouse.io' in careers_url:
                    jobs.extend(self._scrape_greenhouse(careers_url))
                elif 'ashbyhq.com' in careers_url:
                    jobs.extend(self._scrape_ashby(careers_url))
                elif 'workable.com' in careers_url:
                    jobs.extend(self._scrape_workable(careers_url))
                else:
                    # Generic scraping
                    jobs.extend(self._scrape_generic(careers_url))
                
                time.sleep(1)
            except Exception as e:
                print(f"Error scraping {careers_url}: {e}")
        
        # Add startup info to each job
        for job in jobs:
            job['company'] = startup.get('name', '')
            job['company_website'] = website
            job['company_description'] = startup.get('description', '')
        
        return jobs
    
    def _find_careers_pages(self, website: str) -> List[str]:
        """Find potential careers page URLs"""
        if not website.startswith('http'):
            website = f'https://{website}'
        
        # Clean the website URL
        website = website.rstrip('/')
        
        # Common careers page patterns
        career_paths = [
            '/careers',
            '/jobs',
            '/about/careers',
            '/company/careers',
            '/work-with-us',
            '/join-us',
            '/opportunities',
        ]
        
        urls = []
        
        # Try common paths first
        for path in career_paths:
            urls.append(f"{website}{path}")
        
        # Try to find actual careers link on homepage
        try:
            response = self.session.get(website, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Look for career links
                for link in soup.find_all('a', href=True):
                    href = link['href'].lower()
                    text = link.get_text().lower()
                    
                    if any(word in href or word in text for word in ['career', 'job', 'hiring', 'join']):
                        full_url = urljoin(website, link['href'])
                        if full_url not in urls:
                            urls.append(full_url)
        except Exception as e:
            print(f"Error finding careers page for {website}: {e}")
        
        return urls[:3]
    
    def _scrape_lever(self, url: str) -> List[Dict]:
        """Scrape jobs from Lever ATS"""
        jobs = []
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Lever structure
                postings = soup.find_all('div', class_='posting')
                for posting in postings:
                    title_elem = posting.find('h5')
                    location_elem = posting.find('span', class_='location')
                    link_elem = posting.find('a', class_='posting-btn-submit')
                    
                    if title_elem:
                        job = {
                            'title': title_elem.get_text(strip=True),
                            'location': location_elem.get_text(strip=True) if location_elem else 'Not specified',
                            'url': urljoin(url, link_elem['href']) if link_elem else url,
                            'source': 'Lever'
                        }
                        jobs.append(job)
        except Exception as e:
            print(f"Error scraping Lever: {e}")
        
        return jobs
    
    def _scrape_greenhouse(self, url: str) -> List[Dict]:
        """Scrape jobs from Greenhouse ATS"""
        jobs = []
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Greenhouse structure
                postings = soup.find_all('div', class_='opening')
                for posting in postings:
                    title_elem = posting.find('a')
                    location_elem = posting.find('span', class_='location')
                    
                    if title_elem:
                        job = {
                            'title': title_elem.get_text(strip=True),
                            'location': location_elem.get_text(strip=True) if location_elem else 'Not specified',
                            'url': urljoin(url, title_elem['href']),
                            'source': 'Greenhouse'
                        }
                        jobs.append(job)
        except Exception as e:
            print(f"Error scraping Greenhouse: {e}")
        
        return jobs
    
    def _scrape_ashby(self, url: str) -> List[Dict]:
        """Scrape jobs from Ashby ATS"""
        jobs = []
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Ashby uses different structures
                postings = soup.find_all('a', class_='job-post-link')
                for posting in postings:
                    title = posting.find('h3')
                    location = posting.find('span', class_='location')
                    
                    if title:
                        job = {
                            'title': title.get_text(strip=True),
                            'location': location.get_text(strip=True) if location else 'Not specified',
                            'url': urljoin(url, posting['href']),
                            'source': 'Ashby'
                        }
                        jobs.append(job)
        except Exception as e:
            print(f"Error scraping Ashby: {e}")
        
        return jobs
    
    def _scrape_workable(self, url: str) -> List[Dict]:
        """Scrape jobs from Workable ATS"""
        jobs = []
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                postings = soup.find_all('li', class_='job')
                for posting in postings:
                    title_elem = posting.find('a')
                    location_elem = posting.find('span', class_='location')
                    
                    if title_elem:
                        job = {
                            'title': title_elem.get_text(strip=True),
                            'location': location_elem.get_text(strip=True) if location_elem else 'Not specified',
                            'url': urljoin(url, title_elem['href']),
                            'source': 'Workable'
                        }
                        jobs.append(job)
        except Exception as e:
            print(f"Error scraping Workable: {e}")
        
        return jobs
    
    def _scrape_generic(self, url: str) -> List[Dict]:
        """Generic scraper for custom career pages"""
        jobs = []
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code != 200:
                return jobs
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Look for job-related elements
            job_keywords = ['job', 'position', 'role', 'opening', 'opportunity']
            
            # Try to find job listings
            potential_jobs = []
            
            # Method 1: Look for lists with job-related classes
            for keyword in job_keywords:
                elements = soup.find_all(['div', 'li', 'article'], 
                                        class_=lambda x: x and keyword in x.lower())
                potential_jobs.extend(elements)
            
            # Method 2: Look for links with job titles
            for link in soup.find_all('a', href=True):
                text = link.get_text(strip=True)
                href = link['href']
                
                # Check if it looks like a job posting
                if len(text) > 10 and len(text) < 100:
                    if any(word in text.lower() for word in ['engineer', 'developer', 'designer', 
                                                               'manager', 'analyst', 'specialist']):
                        job = {
                            'title': text,
                            'location': 'See posting',
                            'url': urljoin(url, href),
                            'source': 'Website'
                        }
                        jobs.append(job)
            
            # Limit generic results
            jobs = jobs[:20]
            
        except Exception as e:
            print(f"Error in generic scraping: {e}")
        
        return jobs


if __name__ == '__main__':
    scraper = JobScraper()
    test_startup = {
        'name': 'Stripe',
        'website': 'https://stripe.com',
        'description': 'Payment processing'
    }
    jobs = scraper.scrape_jobs(test_startup)
    print(f"Found {len(jobs)} jobs")
    for job in jobs[:3]:
        print(f"  - {job['title']} @ {job.get('location', 'N/A')}")
