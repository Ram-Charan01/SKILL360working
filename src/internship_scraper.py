"""
Internship Scraper - Multi-source internship data fetching
Supports JSearch API, Internshala scraping, and AngelList scraping
"""
import requests
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import re

class InternshipScraper:
    """Fetch internships from multiple sources"""
    
    def __init__(self):
        self.cache_file = 'internship_cache.json'
        self.cache_duration = 24  # hours
        
        # JSearch API configuration (RapidAPI)
        self.jsearch_api_key = os.environ.get('RAPIDAPI_KEY', 'demo_key')
        self.jsearch_url = "https://jsearch.p.rapidapi.com/search"
        
    def fetch_all_internships(self, keywords: str, location: str = "India", 
                              remote_ok: bool = True, count: int = 50) -> List[Dict]:
        """
        Fetch internships from all available sources
        
        Args:
            keywords: Search keywords (e.g., "software engineering")
            location: Location preference
            remote_ok: Include remote internships
            count: Number of internships to fetch
            
        Returns:
            List of internship dictionaries
        """
        # Check cache first
        cached = self._load_cache()
        if cached:
            return self._filter_internships(cached, keywords, location, remote_ok)[:count]
        
        all_internships = []
        
        # Source 1: JSearch API (if API key available)
        if self.jsearch_api_key != 'demo_key':
            try:
                jsearch_internships = self._fetch_from_jsearch(keywords, location)
                all_internships.extend(jsearch_internships)
            except Exception as e:
                print(f"JSearch API error: {e}")
        
        # Source 2: Mock/Demo data (always available for hackathon demo)
        demo_internships = self._get_demo_internships()
        all_internships.extend(demo_internships)
        
        # Source 3: Internshala scraping (simplified for demo)
        try:
            internshala_internships = self._fetch_from_internshala_demo(keywords, location)
            all_internships.extend(internshala_internships)
        except Exception as e:
            print(f"Internshala scraping error: {e}")
        
        # Remove duplicates
        all_internships = self._deduplicate_internships(all_internships)
        
        # Save to cache
        self._save_cache(all_internships)
        
        # Filter and return
        return self._filter_internships(all_internships, keywords, location, remote_ok)[:count]
    
    def _fetch_from_jsearch(self, keywords: str, location: str) -> List[Dict]:
        """Fetch from JSearch API (RapidAPI)"""
        headers = {
            "X-RapidAPI-Key": self.jsearch_api_key,
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }
        
        params = {
            "query": f"{keywords} intern",
            "page": "1",
            "num_pages": "1",
            "employment_types": "INTERN",
            "date_posted": "month"
        }
        
        if location and location != "Remote":
            params["location"] = location
        
        response = requests.get(self.jsearch_url, headers=headers, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            internships = []
            
            for job in data.get('data', []):
                internship = {
                    'title': job.get('job_title', 'Internship'),
                    'company': job.get('employer_name', 'Company'),
                    'location': job.get('job_city', location) or location,
                    'duration': '3 months',
                    'stipend': self._extract_stipend(job.get('job_description', '')),
                    'skills_required': self._extract_skills_from_description(job.get('job_description', '')),
                    'description': job.get('job_description', '')[:500],
                    'application_url': job.get('job_apply_link', '#'),
                    'experience_level': 'Intern',
                    'posted_date': job.get('job_posted_at_datetime_utc', str(datetime.now())),
                    'remote': job.get('job_is_remote', False),
                    'source': 'JSearch'
                }
                internships.append(internship)
            
            return internships
        
        return []
    
    def _fetch_from_internshala_demo(self, keywords: str, location: str) -> List[Dict]:
        """
        Fetch from Internshala (Demo/Mock data)
        In production, would use BeautifulSoup to scrape actual listings
        """
        # For hackathon demo, return structured mock data
        internshala_internships = [
            {
                'title': 'Full Stack Development Intern',
                'company': 'Tech Startup XYZ',
                'location': 'Bangalore',
                'duration': '3 months',
                'stipend': '₹15,000/month',
                'skills_required': ['React', 'Node.js', 'MongoDB', 'JavaScript'],
                'description': 'Work on building scalable web applications using MERN stack. Great learning opportunity.',
                'application_url': 'https://internshala.com/internship/detail/full-stack-dev',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=2)),
                'remote': True,
                'source': 'Internshala'
            },
            {
                'title': 'Machine Learning Intern',
                'company': 'AI Labs India',
                'location': 'Hyderabad',
                'duration': '6 months',
                'stipend': '₹25,000/month',
                'skills_required': ['Python', 'TensorFlow', 'PyTorch', 'Machine Learning'],
                'description': 'Build ML models for computer vision and NLP projects. Research-oriented role.',
                'application_url': 'https://internshala.com/internship/detail/ml-intern',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=1)),
                'remote': False,
                'source': 'Internshala'
            },
            {
                'title': 'Data Science Intern',
                'company': 'Analytics Pro',
                'location': 'Mumbai',
                'duration': '4 months',
                'stipend': '₹20,000/month',
                'skills_required': ['Python', 'Pandas', 'SQL', 'Data Visualization'],
                'description': 'Analyze large datasets, create dashboards, and provide business insights.',
                'application_url': 'https://internshala.com/internship/detail/data-science',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=3)),
                'remote': True,
                'source': 'Internshala'
            },
            {
                'title': 'Android Development Intern',
                'company': 'Mobile Solutions Ltd',
                'location': 'Pune',
                'duration': '3 months',
                'stipend': '₹12,000/month',
                'skills_required': ['Java', 'Kotlin', 'Android SDK', 'Firebase'],
                'description': 'Develop Android applications and features. Work with experienced developers.',
                'application_url': 'https://internshala.com/internship/detail/android-dev',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=4)),
                'remote': False,
                'source': 'Internshala'
            },
            {
                'title': 'Frontend Developer Intern',
                'company': 'Design Studio Pro',
                'location': 'Remote',
                'duration': '3 months',
                'stipend': '₹18,000/month',
                'skills_required': ['React', 'JavaScript', 'CSS', 'HTML', 'Figma'],
                'description': 'Create beautiful, responsive user interfaces. Design-focused development role.',
                'application_url': 'https://internshala.com/internship/detail/frontend-intern',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=1)),
                'remote': True,
                'source': 'Internshala'
            }
        ]
        
        return internshala_internships
    
    def _get_demo_internships(self) -> List[Dict]:
        """
        High-quality demo internships for hackathon demonstration
        Includes top companies and realistic data
        """
        demo_internships = [
            {
                'title': 'Software Engineering Intern',
                'company': 'Google',
                'location': 'Bangalore',
                'duration': '3 months',
                'stipend': '₹50,000/month',
                'skills_required': ['Python', 'Java', 'Data Structures', 'Algorithms'],
                'description': 'Work on cutting-edge projects with world-class engineers. Build scalable systems used by millions.',
                'application_url': 'https://careers.google.com/jobs/results/?q=intern',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=5)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'Cloud Engineering Intern',
                'company': 'Microsoft',
                'location': 'Hyderabad',
                'duration': '6 months',
                'stipend': '₹45,000/month',
                'skills_required': ['Python', 'Azure', 'Cloud Computing', 'Docker'],
                'description': 'Join Azure team to build cloud infrastructure. Learn from industry experts.',
                'application_url': 'https://careers.microsoft.com/students/internships',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=3)),
                'remote': True,
                'source': 'Demo'
            },
            {
                'title': 'AI/ML Research Intern',
                'company': 'Amazon',
                'location': 'Bangalore',
                'duration': '5 months',
                'stipend': '₹48,000/month',
                'skills_required': ['Python', 'TensorFlow', 'Machine Learning', 'NLP'],
                'description': 'Research and develop ML models for Alexa and AWS. Publish research papers.',
                'application_url': 'https://amazon.jobs/en/search?base_query=intern',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=2)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'Full Stack Developer Intern',
                'company': 'Flipkart',
                'location': 'Bangalore',
                'duration': '4 months',
                'stipend': '₹35,000/month',
                'skills_required': ['React', 'Node.js', 'Java', 'MongoDB'],
                'description': 'Build features for India\'s largest e-commerce platform. End-to-end development.',
                'application_url': 'https://www.flipkartcareers.com/',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=4)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'Backend Engineering Intern',
                'company': 'Uber',
                'location': 'Bangalore',
                'duration': '3 months',
                'stipend': '₹40,000/month',
                'skills_required': ['Go', 'Python', 'Microservices', 'Kubernetes'],
                'description': 'Build scalable backend services for Uber\'s global platform. Distributed systems experience.',
                'application_url': 'https://www.uber.com/us/en/careers/teams/university/',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=6)),
                'remote': True,
                'source': 'Demo'
            },
            {
                'title': 'Data Engineering Intern',
                'company': 'Swiggy',
                'location': 'Bangalore',
                'duration': '3 months',
                'stipend': '₹30,000/month',
                'skills_required': ['Python', 'SQL', 'Apache Spark', 'ETL'],
                'description': 'Build data pipelines to process millions of orders. Big data experience.',
                'application_url': 'https://careers.swiggy.com/#/',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=7)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'iOS Development Intern',
                'company': 'PayTM',
                'location': 'Noida',
                'duration': '3 months',
                'stipend': '₹28,000/month',
                'skills_required': ['Swift', 'iOS', 'Xcode', 'REST APIs'],
                'description': 'Develop features for PayTM\'s iOS app used by 300M+ users.',
                'application_url': 'https://paytm.com/careers/',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=5)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'Blockchain Intern',
                'company': 'Polygon',
                'location': 'Remote',
                'duration': '4 months',
                'stipend': '₹35,000/month',
                'skills_required': ['Solidity', 'Web3', 'JavaScript', 'Ethereum'],
                'description': 'Work on Ethereum scaling solutions. Cutting-edge blockchain technology.',
                'application_url': 'https://polygon.technology/careers',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=3)),
                'remote': True,
                'source': 'Demo'
            },
            {
                'title': 'DevOps Intern',
                'company': 'Zomato',
                'location': 'Gurgaon',
                'duration': '3 months',
                'stipend': '₹25,000/month',
                'skills_required': ['Docker', 'Kubernetes', 'CI/CD', 'AWS'],
                'description': 'Manage infrastructure for food delivery platform. Learn DevOps best practices.',
                'application_url': 'https://www.zomato.com/careers',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=2)),
                'remote': False,
                'source': 'Demo'
            },
            {
                'title': 'Product Management Intern',
                'company': 'CRED',
                'location': 'Bangalore',
                'duration': '3 months',
                'stipend': '₹30,000/month',
                'skills_required': ['Product Strategy', 'Analytics', 'SQL', 'Communication'],
                'description': 'Define product roadmap and work with engineering teams. Non-technical role.',
                'application_url': 'https://careers.cred.club/',
                'experience_level': 'Intern',
                'posted_date': str(datetime.now() - timedelta(days=4)),
                'remote': False,
                'source': 'Demo'
            }
        ]
        
        return demo_internships
    
    def _extract_skills_from_description(self, description: str) -> List[str]:
        """Extract technical skills from job description"""
        common_skills = [
            'python', 'java', 'javascript', 'react', 'node', 'angular', 'vue',
            'django', 'flask', 'spring', 'sql', 'mongodb', 'postgresql',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'git',
            'machine learning', 'deep learning', 'tensorflow', 'pytorch',
            'html', 'css', 'typescript', 'go', 'rust', 'c++', 'c#',
            'android', 'ios', 'swift', 'kotlin', 'flutter', 'react native'
        ]
        
        description_lower = description.lower()
        found_skills = []
        
        for skill in common_skills:
            if skill in description_lower:
                found_skills.append(skill.title())
        
        return found_skills[:10]  # Limit to 10 skills
    
    def _extract_stipend(self, description: str) -> str:
        """Extract stipend from description"""
        # Look for patterns like ₹15000, $500, 15k, etc.
        patterns = [
            r'₹\s*\d+[,\d]*',
            r'\$\s*\d+[,\d]*',
            r'\d+k?\s*per\s*month',
            r'\d+[,\d]*\s*INR'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, description, re.IGNORECASE)
            if match:
                return match.group(0)
        
        return 'Stipend not disclosed'
    
    def _filter_internships(self, internships: List[Dict], keywords: str, 
                           location: str, remote_ok: bool) -> List[Dict]:
        """Filter internships based on preferences"""
        filtered = []
        keywords_lower = keywords.lower()
        
        for internship in internships:
            # Keyword match
            title_match = keywords_lower in internship['title'].lower()
            desc_match = keywords_lower in internship.get('description', '').lower()
            
            if not (title_match or desc_match):
                continue
            
            # Location match
            if location and location != "All":
                if location.lower() not in internship['location'].lower() and not internship.get('remote'):
                    if not remote_ok:
                        continue
            
            filtered.append(internship)
        
        return filtered
    
    def _deduplicate_internships(self, internships: List[Dict]) -> List[Dict]:
        """Remove duplicate internships based on title and company"""
        seen = set()
        unique = []
        
        for internship in internships:
            key = (internship['title'].lower(), internship['company'].lower())
            if key not in seen:
                seen.add(key)
                unique.append(internship)
        
        return unique
    
    def _load_cache(self) -> Optional[List[Dict]]:
        """Load cached internships if valid"""
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    cache_data = json.load(f)
                
                cache_time = datetime.fromisoformat(cache_data['timestamp'])
                if datetime.now() - cache_time < timedelta(hours=self.cache_duration):
                    return cache_data['internships']
        except Exception as e:
            print(f"Cache load error: {e}")
        
        return None
    
    def _save_cache(self, internships: List[Dict]) -> None:
        """Save internships to cache"""
        try:
            cache_data = {
                'timestamp': datetime.now().isoformat(),
                'internships': internships
            }
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, indent=2)
        except Exception as e:
            print(f"Cache save error: {e}")


# Global instance
_scraper = None

def get_internship_scraper():
    """Get global scraper instance"""
    global _scraper
    if _scraper is None:
        _scraper = InternshipScraper()
    return _scraper
