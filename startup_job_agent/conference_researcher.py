"""
Module to search for startup involvement in academic conferences
Tracks papers, speakers, booths, and attendees from major conferences
"""
import requests
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import re
import json
import os
from config import get_config


class ConferenceResearcher:
    """Research startup involvement in academic conferences"""
    
    # Major AI/ML/HCI conferences to track
    CONFERENCES = {
        'neurips': {
            'name': 'NeurIPS',
            'full_name': 'Conference on Neural Information Processing Systems',
            'domains': ['neurips.cc'],
            'typical_months': [12]
        },
        'icml': {
            'name': 'ICML',
            'full_name': 'International Conference on Machine Learning',
            'domains': ['icml.cc'],
            'typical_months': [7]
        },
        'iclr': {
            'name': 'ICLR',
            'full_name': 'International Conference on Learning Representations',
            'domains': ['iclr.cc'],
            'typical_months': [5]
        },
        'acl': {
            'name': 'ACL',
            'full_name': 'Association for Computational Linguistics',
            'domains': ['aclweb.org'],
            'typical_months': [7]
        },
        'chi': {
            'name': 'CHI',
            'full_name': 'Conference on Human Factors in Computing Systems',
            'domains': ['chi2024.acm.org', 'sigchi.org'],
            'typical_months': [4, 5]
        },
        'recsys': {
            'name': 'RecSys',
            'full_name': 'ACM Conference on Recommender Systems',
            'domains': ['recsys.acm.org'],
            'typical_months': [9, 10]
        }
    }
    
    def __init__(self):
        self.cache_dir = get_config('cache.directory')
        self.cache_file = os.path.join(self.cache_dir, 'conference_cache.json')
        self.semantic_scholar_api = "https://api.semanticscholar.org/graph/v1"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Academic-Research-Bot/1.0'
        })
    
    def research_company(self, startup: Dict) -> Dict:
        """
        Research a company's involvement in conferences
        Returns dict with papers, speakers, booths, attendees, and Twitter activity
        """
        company_name = startup.get('name', '')
        print(f"  Researching {company_name}...")
        
        result = {
            'company': company_name,
            'website': startup.get('website', ''),
            'conferences': {},
            'twitter_activity': [],
            'summary': {
                'total_papers': 0,
                'total_speakers': 0,
                'total_booths': 0,
                'conferences_attended': []
            }
        }
        
        # Search each conference
        for conf_id, conf_info in self.CONFERENCES.items():
            conf_data = self._search_conference(company_name, conf_id, conf_info)
            if conf_data['has_activity']:
                result['conferences'][conf_id] = conf_data
                result['summary']['total_papers'] += len(conf_data.get('papers', []))
                result['summary']['total_speakers'] += len(conf_data.get('speakers', []))
                if conf_data.get('is_sponsor'):
                    result['summary']['total_booths'] += 1
                    result['summary']['conferences_attended'].append(conf_info['name'])
        
        # Search Twitter activity
        result['twitter_activity'] = self._search_twitter(company_name, startup.get('website', ''))
        
        return result
    
    def _search_conference(self, company_name: str, conf_id: str, conf_info: Dict) -> Dict:
        """Search for company involvement in a specific conference"""
        conf_data = {
            'name': conf_info['name'],
            'full_name': conf_info['full_name'],
            'papers': [],
            'speakers': [],
            'attendees': [],
            'is_sponsor': False,
            'booth_info': None,
            'has_activity': False
        }
        
        # Search for papers
        papers = self._search_papers(company_name, conf_id)
        if papers:
            conf_data['papers'] = papers
            conf_data['has_activity'] = True
        
        # Search for speakers/presentations
        speakers = self._search_speakers(company_name, conf_id)
        if speakers:
            conf_data['speakers'] = speakers
            conf_data['has_activity'] = True
        
        # Search for sponsorship/booths
        sponsor_info = self._search_sponsorship(company_name, conf_id, conf_info)
        if sponsor_info:
            conf_data['is_sponsor'] = True
            conf_data['booth_info'] = sponsor_info
            conf_data['has_activity'] = True
        
        # Search for attendees
        attendees = self._search_attendees(company_name, conf_id)
        if attendees:
            conf_data['attendees'] = attendees
            conf_data['has_activity'] = True
        
        return conf_data
    
    def _search_papers(self, company_name: str, conf_id: str) -> List[Dict]:
        """Search for papers from company at conference using Semantic Scholar"""
        papers = []
        
        try:
            # Search Semantic Scholar for papers
            query = f"{company_name} {self.CONFERENCES[conf_id]['name']}"
            url = f"{self.semantic_scholar_api}/paper/search"
            
            params = {
                'query': query,
                'limit': 20,
                'fields': 'title,authors,year,venue,abstract,url,citationCount'
            }
            
            response = self.session.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                
                for paper in data.get('data', []):
                    # Check if paper is from this conference
                    venue = paper.get('venue', '').lower()
                    conf_name = self.CONFERENCES[conf_id]['name'].lower()
                    
                    if conf_name in venue or conf_id in venue:
                        # Check if any author is affiliated with the company
                        authors_from_company = []
                        for author in paper.get('authors', []):
                            author_name = author.get('name', '')
                            # This is a heuristic - would need affiliation data
                            authors_from_company.append(author_name)
                        
                        if authors_from_company:
                            papers.append({
                                'title': paper.get('title', ''),
                                'authors': authors_from_company,
                                'year': paper.get('year', ''),
                                'url': paper.get('url', ''),
                                'citations': paper.get('citationCount', 0),
                                'abstract': paper.get('abstract', '')[:200] + '...' if paper.get('abstract') else ''
                            })
        
        except Exception as e:
            print(f"    Error searching papers: {e}")
        
        # Also try ArXiv search
        arxiv_papers = self._search_arxiv(company_name, conf_id)
        papers.extend(arxiv_papers)
        
        return papers[:10]  # Limit to top 10
    
    def _search_arxiv(self, company_name: str, conf_id: str) -> List[Dict]:
        """Search ArXiv for preprints mentioning company and conference"""
        papers = []
        
        try:
            query = f"{company_name} {self.CONFERENCES[conf_id]['name']}"
            url = "http://export.arxiv.org/api/query"
            
            params = {
                'search_query': f'all:{query}',
                'start': 0,
                'max_results': 10
            }
            
            response = self.session.get(url, params=params, timeout=10)
            if response.status_code == 200:
                # Parse XML response
                import xml.etree.ElementTree as ET
                root = ET.fromstring(response.content)
                
                ns = {'atom': 'http://www.w3.org/2005/Atom'}
                entries = root.findall('atom:entry', ns)
                
                for entry in entries:
                    title = entry.find('atom:title', ns)
                    authors = entry.findall('atom:author', ns)
                    published = entry.find('atom:published', ns)
                    link = entry.find('atom:id', ns)
                    summary = entry.find('atom:summary', ns)
                    
                    if title is not None:
                        papers.append({
                            'title': title.text.strip(),
                            'authors': [a.find('atom:name', ns).text for a in authors if a.find('atom:name', ns) is not None],
                            'year': published.text[:4] if published is not None else '',
                            'url': link.text if link is not None else '',
                            'citations': 0,
                            'abstract': summary.text[:200] + '...' if summary is not None else '',
                            'source': 'arXiv'
                        })
        
        except Exception as e:
            print(f"    Error searching arXiv: {e}")
        
        return papers
    
    def _search_speakers(self, company_name: str, conf_id: str) -> List[Dict]:
        """Search for company employees as speakers/presenters"""
        speakers = []
        
        # This would typically use conference APIs or scrape conference websites
        # For now, we'll create a structure that can be filled manually or via API
        
        try:
            # Try to search conference website
            conf_info = self.CONFERENCES[conf_id]
            
            # Search for keynotes, invited talks, tutorials mentioning company
            # This is a placeholder - actual implementation would scrape conference sites
            
            speakers.append({
                'name': 'To be found via conference website',
                'role': 'Check conference program',
                'talk_title': f'Search {conf_info["name"]} program for {company_name}',
                'session_type': 'Various'
            })
        
        except Exception as e:
            print(f"    Error searching speakers: {e}")
        
        return []  # Return empty for now - needs manual verification
    
    def _search_sponsorship(self, company_name: str, conf_id: str, conf_info: Dict) -> Optional[Dict]:
        """Check if company was a sponsor/exhibitor"""
        
        try:
            # Try to find sponsorship information
            # This would typically scrape conference sponsor pages
            
            # For now, return structure that can be filled
            return None
        
        except Exception as e:
            print(f"    Error checking sponsorship: {e}")
        
        return None
    
    def _search_attendees(self, company_name: str, conf_id: str) -> List[Dict]:
        """Find attendees from company (via LinkedIn, Twitter, etc.)"""
        attendees = []
        
        # This would search:
        # 1. LinkedIn posts mentioning conference + company
        # 2. Twitter posts from company employees at conference
        # 3. Conference attendee lists (if public)
        
        # For now, provide structure for manual research
        attendees.append({
            'name': 'Search LinkedIn for attendees',
            'source': 'LinkedIn',
            'query': f'{company_name} {self.CONFERENCES[conf_id]["name"]}',
            'note': 'Check employee LinkedIn posts during conference dates'
        })
        
        return []  # Return empty - needs API integration
    
    def _search_twitter(self, company_name: str, website: str) -> List[Dict]:
        """Search Twitter for company posts about conferences"""
        tweets = []
        
        try:
            # This would use Twitter API to search for:
            # 1. Company official account tweets mentioning conferences
            # 2. Employee tweets about attending conferences
            # 3. Conference hashtags + company mentions
            
            # For now, provide search queries that can be run manually
            for conf_id, conf_info in self.CONFERENCES.items():
                tweets.append({
                    'conference': conf_info['name'],
                    'search_query': f'from:{company_name} OR #{conf_info["name"]} {company_name}',
                    'note': 'Run this search on Twitter/X',
                    'manual_search_url': f'https://twitter.com/search?q={company_name}%20{conf_info["name"]}'
                })
        
        except Exception as e:
            print(f"    Error searching Twitter: {e}")
        
        return tweets


def generate_conference_report(companies_data: List[Dict]) -> Dict:
    """Generate summary statistics for conference research"""
    
    report = {
        'research_date': datetime.now().strftime('%Y-%m-%d'),
        'total_companies': len(companies_data),
        'companies_with_activity': 0,
        'total_papers': 0,
        'total_speakers': 0,
        'total_sponsors': 0,
        'by_conference': {conf_id: {
            'companies': 0,
            'papers': 0,
            'speakers': 0
        } for conf_id in ConferenceResearcher.CONFERENCES.keys()},
        'top_active_companies': []
    }
    
    for company_data in companies_data:
        if company_data['summary']['total_papers'] > 0 or \
           company_data['summary']['total_speakers'] > 0 or \
           company_data['summary']['total_booths'] > 0:
            report['companies_with_activity'] += 1
            report['total_papers'] += company_data['summary']['total_papers']
            report['total_speakers'] += company_data['summary']['total_speakers']
            report['total_sponsors'] += company_data['summary']['total_booths']
            
            # Track top companies
            report['top_active_companies'].append({
                'name': company_data['company'],
                'papers': company_data['summary']['total_papers'],
                'conferences': company_data['summary']['conferences_attended']
            })
        
        # Aggregate by conference
        for conf_id, conf_data in company_data.get('conferences', {}).items():
            report['by_conference'][conf_id]['companies'] += 1
            report['by_conference'][conf_id]['papers'] += len(conf_data.get('papers', []))
            report['by_conference'][conf_id]['speakers'] += len(conf_data.get('speakers', []))
    
    # Sort top companies
    report['top_active_companies'].sort(key=lambda x: x['papers'], reverse=True)
    report['top_active_companies'] = report['top_active_companies'][:10]
    
    return report


if __name__ == '__main__':
    researcher = ConferenceResearcher()
    
    # Test with a few companies
    test_companies = [
        {'name': 'OpenAI', 'website': 'https://openai.com'},
        {'name': 'Anthropic', 'website': 'https://anthropic.com'},
        {'name': 'Databricks', 'website': 'https://databricks.com'}
    ]
    
    for company in test_companies:
        result = researcher.research_company(company)
        print(f"\n{result['company']}:")
        print(f"  Papers: {result['summary']['total_papers']}")
        print(f"  Conferences: {', '.join(result['summary']['conferences_attended'])}")
