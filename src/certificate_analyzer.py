"""
Certificate Analyzer
Comprehensive certificate validation with platform verification, skill extraction,
and credibility assessment. Supports URL verification, PDF upload, and GitHub scanning.
"""
import re
import requests
from datetime import datetime
from collections import defaultdict
import streamlit as st

class CertificateAnalyzer:
    """Analyzes and validates certificates from multiple sources"""
    
    # Trusted certificate platforms
    TRUSTED_PLATFORMS = {
        'coursera': {
            'name': 'Coursera',
            'trust_score': 1.0,
            'url_patterns': [r'coursera\.org/verify/[A-Z0-9]+', r'coursera\.org/account/accomplishments'],
            'cert_id_pattern': r'[A-Z0-9]{10,15}',
            'category': 'MOOC'
        },
        'edx': {
            'name': 'edX',
            'trust_score': 1.0,
            'url_patterns': [r'credentials\.edx\.org', r'courses\.edx\.org/certificates'],
            'cert_id_pattern': r'[a-f0-9]{32}',
            'category': 'MOOC'
        },
        'udemy': {
            'name': 'Udemy',
            'trust_score': 0.7,
            'url_patterns': [r'udemy\.com/certificate/', r'ude\.my/UC-'],
            'cert_id_pattern': r'UC-[A-Z0-9-]+',
            'category': 'MOOC'
        },
        'aws': {
            'name': 'Amazon Web Services',
            'trust_score': 1.0,
            'url_patterns': [r'aws\.amazon\.com/verification', r'credly\.com/badges/.*aws'],
            'cert_id_pattern': r'AWS-[A-Z0-9-]+',
            'category': 'Industry'
        },
        'google cloud': {
            'name': 'Google Cloud',
            'trust_score': 1.0,
            'url_patterns': [r'google\.com/cloudskillsboost', r'credly\.com/badges/.*google'],
            'cert_id_pattern': r'[A-Z0-9]{20,}',
            'category': 'Industry'
        },
        'microsoft': {
            'name': 'Microsoft',
            'trust_score': 1.0,
            'url_patterns': [r'learn\.microsoft\.com/.*credentials', r'credly\.com/badges/.*microsoft'],
            'cert_id_pattern': r'[A-Z0-9-]{20,}',
            'category': 'Industry'
        },
        'meta': {
            'name': 'Meta',
            'trust_score': 0.9,
            'url_patterns': [r'coursera\.org/.*meta', r'credly\.com/badges/.*meta'],
            'cert_id_pattern': r'[A-Z0-9]+',
            'category': 'Industry'
        },
        'ibm': {
            'name': 'IBM',
            'trust_score': 0.95,
            'url_patterns': [r'credly\.com/badges/.*ibm', r'ibm\.com/certify'],
            'cert_id_pattern': r'[A-Z0-9-]+',
            'category': 'Industry'
        },
        'linkedin learning': {
            'name': 'LinkedIn Learning',
            'trust_score': 0.8,
            'url_patterns': [r'linkedin\.com/learning/certificates'],
            'cert_id_pattern': r'[A-Za-z0-9]+',
            'category': 'Professional'
        },
        'credly': {
            'name': 'Credly',
            'trust_score': 0.95,
            'url_patterns': [r'credly\.com/badges/[a-f0-9-]+'],
            'cert_id_pattern': r'[a-f0-9-]{36}',
            'category': 'Badge Platform'
        }
    }
    
    # Certificate to skills mapping
    CERTIFICATE_SKILLS = {
        'aws certified solutions architect': ['AWS', 'Cloud Architecture', 'EC2', 'S3', 'VPC', 'IAM', 'CloudFormation'],
        'aws certified developer': ['AWS', 'Lambda', 'DynamoDB', 'API Gateway', 'CloudWatch'],
        'aws certified sysops': ['AWS', 'Systems Operations', 'Monitoring', 'Security', 'Networking'],
        'google cloud professional': ['GCP', 'Cloud Computing', 'Kubernetes', 'BigQuery', 'Cloud Storage'],
        'google cloud associate': ['GCP', 'Cloud Fundamentals', 'Compute Engine', 'Cloud Storage'],
        'microsoft azure fundamentals': ['Azure', 'Cloud Computing', 'Virtual Machines', 'Azure Storage'],
        'microsoft azure administrator': ['Azure', 'Administration', 'Networking', 'Security', 'Monitoring'],
        'machine learning': ['Machine Learning', 'Python', 'TensorFlow', 'Data Science', 'Neural Networks'],
        'deep learning': ['Deep Learning', 'Neural Networks', 'TensorFlow', 'PyTorch', 'CNN', 'RNN'],
        'data science': ['Data Science', 'Python', 'Pandas', 'NumPy', 'Statistics', 'Visualization'],
        'full stack': ['Full Stack', 'Frontend', 'Backend', 'JavaScript', 'Databases', 'APIs'],
        'react': ['React', 'JavaScript', 'Frontend', 'JSX', 'Redux', 'Hooks'],
        'node.js': ['Node.js', 'JavaScript', 'Backend', 'Express', 'APIs'],
        'python': ['Python', 'Programming', 'Data Structures', 'OOP'],
        'java': ['Java', 'Programming', 'OOP', 'Spring', 'Backend'],
        'docker': ['Docker', 'Containers', 'DevOps', 'Kubernetes'],
        'kubernetes': ['Kubernetes', 'Container Orchestration', 'DevOps', 'Cloud Native'],
        'devops': ['DevOps', 'CI/CD', 'Automation', 'Cloud', 'Monitoring'],
        'cybersecurity': ['Cybersecurity', 'Security', 'Network Security', 'Encryption'],
        'ethical hacking': ['Ethical Hacking', 'Penetration Testing', 'Security', 'Network Security'],
        'sql': ['SQL', 'Databases', 'Data Querying', 'MySQL', 'PostgreSQL'],
        'mongodb': ['MongoDB', 'NoSQL', 'Databases', 'JSON'],
        'frontend': ['Frontend', 'HTML', 'CSS', 'JavaScript', 'Responsive Design'],
        'backend': ['Backend', 'APIs', 'Databases', 'Server Management'],
        'web development': ['Web Development', 'HTML', 'CSS', 'JavaScript', 'Frontend', 'Backend'],
        'mobile development': ['Mobile Development', 'iOS', 'Android', 'React Native', 'Flutter'],
        'blockchain': ['Blockchain', 'Cryptocurrency', 'Smart Contracts', 'Ethereum'],
        'artificial intelligence': ['AI', 'Machine Learning', 'Neural Networks', 'Python'],
    }
    
    def __init__(self):
        self.verified_certificates = []
        
    def verify_certificate_url(self, url):
        """
        Verify certificate authenticity by checking the URL with the platform
        
        Args:
            url: Certificate verification URL
            
        Returns:
            dict with verification results
        """
        url_lower = url.lower()
        
        # Detect platform
        detected_platform = None
        for platform_key, platform_info in self.TRUSTED_PLATFORMS.items():
            for pattern in platform_info['url_patterns']:
                if re.search(pattern, url_lower):
                    detected_platform = platform_key
                    break
            if detected_platform:
                break
        
        if not detected_platform:
            return {
                'verified': False,
                'platform': 'Unknown',
                'trust_score': 0.3,
                'message': 'Unknown certificate platform',
                'method': 'URL Analysis'
            }
        
        platform_info = self.TRUSTED_PLATFORMS[detected_platform]
        
        # Try to verify URL accessibility
        try:
            response = requests.head(url, timeout=5, allow_redirects=True)
            url_accessible = response.status_code == 200
        except:
            url_accessible = False
        
        if url_accessible:
            verification_status = 'Verified'
            trust_score = platform_info['trust_score']
            message = f"Certificate verified by {platform_info['name']}"
        else:
            verification_status = 'URL Format Valid'
            trust_score = platform_info['trust_score'] * 0.8
            message = f"Valid {platform_info['name']} URL format (couldn't verify accessibility)"
        
        return {
            'verified': url_accessible,
            'platform': platform_info['name'],
            'trust_score': trust_score,
            'category': platform_info['category'],
            'verification_status': verification_status,
            'message': message,
            'method': 'URL Verification',
            'url': url
        }
    
    def analyze_certificate_text(self, text, source='upload'):
        """
        Analyze certificate text to extract information and validate
        
        Args:
            text: Certificate text content
            source: Source of certificate (upload, github, manual)
            
        Returns:
            dict with certificate analysis
        """
        if not text or len(text) < 20:
            return {'error': 'Invalid certificate text'}
        
        text_lower = text.lower()
        
        # Detect platform
        detected_platform = None
        platform_info = None
        
        for platform_key, info in self.TRUSTED_PLATFORMS.items():
            if platform_key in text_lower or info['name'].lower() in text_lower:
                detected_platform = platform_key
                platform_info = info
                break
        
        # Extract certificate name
        certificate_name = self._extract_certificate_name(text)
        
        # Extract skills
        skills = self._extract_skills_from_text(text_lower)
        
        # Extract date
        completion_date = self._extract_date(text)
        
        # Extract URLs if present
        urls = re.findall(r'https?://[^\s]+', text)
        verification_url = None
        for url in urls:
            if any(pattern in url.lower() for patterns in [p['url_patterns'] for p in self.TRUSTED_PLATFORMS.values()] for pattern in patterns):
                verification_url = url
                break
        
        # Calculate credibility
        if platform_info:
            credibility_score = platform_info['trust_score']
            credibility_level = 'High' if credibility_score >= 0.9 else 'Medium' if credibility_score >= 0.7 else 'Low'
        else:
            credibility_score = 0.5
            credibility_level = 'Unknown'
        
        return {
            'certificate_name': certificate_name,
            'platform': platform_info['name'] if platform_info else 'Unknown',
            'platform_category': platform_info['category'] if platform_info else 'Unknown',
            'skills': skills,
            'completion_date': completion_date,
            'credibility_score': credibility_score,
            'credibility_level': credibility_level,
            'verification_url': verification_url,
            'source': source,
            'verified': verification_url is not None
        }
    
    def _extract_certificate_name(self, text):
        """Extract certificate name from text"""
        # Common certificate title patterns
        patterns = [
            r'Certificate of [A-Za-z\s]+',
            r'[A-Z][A-Za-z\s]+ Certificate',
            r'Certified [A-Za-z\s]+',
            r'Professional Certificate in [A-Za-z\s]+',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0).strip()
        
        # Fallback: first line or first 50 chars
        lines = text.split('\n')
        for line in lines[:5]:
            if len(line.strip()) > 10:
                return line.strip()[:80]
        
        return 'Certificate'
    
    def _extract_skills_from_text(self, text_lower):
        """Extract skills from certificate text"""
        extracted_skills = set()
        
        # Check against skill mappings
        for cert_keyword, skills in self.CERTIFICATE_SKILLS.items():
            if cert_keyword in text_lower:
                extracted_skills.update(skills)
        
        # Common tech keywords
        tech_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node',
            'django', 'flask', 'spring', 'aws', 'azure', 'gcp', 'docker', 
            'kubernetes', 'machine learning', 'data science', 'sql', 'mongodb',
            'devops', 'cloud', 'frontend', 'backend', 'full stack'
        ]
        
        for keyword in tech_keywords:
            if keyword in text_lower:
                extracted_skills.add(keyword.title())
        
        return list(extracted_skills) if extracted_skills else ['General Skills']
    
    def _extract_date(self, text):
        """Extract completion date from certificate text"""
        # Date patterns
        date_patterns = [
            r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}\b',
            r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
            r'\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b',
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0)
        
        return 'Date not found'
    
    def scan_github_for_certificates(self, github_data):
        """
        Scan GitHub profile/repos for certificate URLs
        
        Args:
            github_data: GitHub analysis data from github_analyzer
            
        Returns:
            list of detected certificates
        """
        certificates = []
        
        if 'error' in github_data:
            return certificates
        
        # Check profile bio
        bio = github_data.get('profile', {}).get('bio', '')
        if bio:
            certs = self._extract_certificates_from_text(bio, 'GitHub Bio')
            certificates.extend(certs)
        
        # Check top repos descriptions
        for repo in github_data.get('top_repos', [])[:5]:
            description = repo.get('description', '')
            if description:
                certs = self._extract_certificates_from_text(description, f"Repo: {repo.get('name', 'Unknown')}")
                certificates.extend(certs)
        
        return certificates
    
    def _extract_certificates_from_text(self, text, source):
        """Extract certificate URLs from text"""
        certificates = []
        
        if not text:
            return certificates
        
        # Find URLs
        urls = re.findall(r'https?://[^\s\)]+', text)
        
        for url in urls:
            # Check if URL matches certificate patterns
            for platform_key, platform_info in self.TRUSTED_PLATFORMS.items():
                for pattern in platform_info['url_patterns']:
                    if re.search(pattern, url.lower()):
                        cert_info = self.verify_certificate_url(url)
                        cert_info['source'] = source
                        cert_info['detected_from'] = 'GitHub'
                        certificates.append(cert_info)
                        break
        
        return certificates


@st.cache_data(ttl=3600)
def verify_certificate_url(url):
    """Cached certificate URL verification"""
    analyzer = CertificateAnalyzer()
    return analyzer.verify_certificate_url(url)


@st.cache_data(ttl=3600)
def analyze_certificate_text(text, source='upload'):
    """Cached certificate text analysis"""
    analyzer = CertificateAnalyzer()
    return analyzer.analyze_certificate_text(text, source)


def scan_github_certificates(github_data):
    """Scan GitHub for certificates"""
    analyzer = CertificateAnalyzer()
    return analyzer.scan_github_for_certificates(github_data)
