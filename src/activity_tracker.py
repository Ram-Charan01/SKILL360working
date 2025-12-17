"""
Extracurricular Activity Tracker
Comprehensive system for tracking hackathons, club work, freelancing, volunteering, and speaking engagements
with impact scoring, proof validation, and skill extraction
"""
import re
import requests
from datetime import datetime, timedelta
from collections import defaultdict, Counter
import streamlit as st

class ActivityTracker:
    """Tracks and analyzes extracurricular activities"""
    
    # Activity type definitions
    ACTIVITY_TYPES = {
        'hackathon': {
            'name': 'Hackathon',
            'emoji': '🏆',
            'fields': ['name', 'date', 'position', 'project_name', 'tech_stack', 'award', 'proof_url'],
            'impact_weights': {
                'winner': 95,
                'top_3': 85,
                'finalist': 75,
                'participant': 60
            }
        },
        'club': {
            'name': 'Club Work',
            'emoji': '👥',
            'fields': ['organization', 'role', 'start_date', 'end_date', 'description', 'achievements'],
            'impact_weights': {
                'president': 90,
                'vice_president': 85,
                'lead': 80,
                'coordinator': 75,
                'member': 60
            }
        },
        'freelance': {
            'name': 'Freelancing',
            'emoji': '💼',
            'fields': ['project_name', 'client', 'tech_stack', 'duration', 'earnings', 'description', 'proof_url'],
            'impact_weights': {
                '10+': 85,
                '5-9': 75,
                '3-4': 65,
                '1-2': 55
            }
        },
        'volunteer': {
            'name': 'Volunteering',
            'emoji': '🤝',
            'fields': ['cause', 'organization', 'hours', 'start_date', 'end_date', 'impact_description'],
            'impact_weights': {
                '100+': 85,
                '50-99': 75,
                '20-49': 65,
                '1-19': 55
            }
        },
        'speaking': {
            'name': 'Public Speaking',
            'emoji': '🎤',
            'fields': ['event_name', 'topic', 'date', 'audience_size', 'recording_url', 'description'],
            'impact_weights': {
                '500+': 90,
                '200-499': 80,
                '50-199': 70,
                '1-49': 60
            }
        }
    }
    
    # Common tech keywords for skill extraction
    TECH_KEYWORDS = [
        'python', 'java', 'javascript', 'typescript', 'react', 'node', 'angular', 'vue',
        'django', 'flask', 'fastapi', 'spring', 'express', 'mongodb', 'postgresql', 'mysql',
        'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'tensorflow', 'pytorch', 'scikit-learn',
        'git', 'ci/cd', 'rest api', 'graphql', 'microservices', 'machine learning', 'deep learning',
        'nlp', 'computer vision', 'blockchain', 'web3', 'solidity', 'flutter', 'react native',
        'ios', 'android', 'kotlin', 'swift', 'rust', 'go', 'c++', 'c#', 'php', 'ruby'
    ]
    
    def __init__(self):
        self.activities = []
    
    def calculate_impact_score(self, activity):
        """Calculate impact score for an activity (0-100)"""
        activity_type = activity.get('type', '')
        
        if activity_type not in self.ACTIVITY_TYPES:
            return 50
        
        type_info = self.ACTIVITY_TYPES[activity_type]
        base_score = 50
        
        # Type-specific scoring
        if activity_type == 'hackathon':
            position = activity.get('position', '').lower()
            award = activity.get('award', '').lower()
            
            if 'winner' in position or 'winner' in award or '1st' in position:
                base_score = type_info['impact_weights']['winner']
            elif 'top 3' in position or 'runner' in award or '2nd' in position or '3rd' in position:
                base_score = type_info['impact_weights']['top_3']
            elif 'finalist' in position:
                base_score = type_info['impact_weights']['finalist']
            else:
                base_score = type_info['impact_weights']['participant']
            
            # Bonus for proof
            if activity.get('proof_url'):
                base_score = min(100, base_score + 5)
        
        elif activity_type == 'club':
            role = activity.get('role', '').lower()
            
            if 'president' in role:
                base_score = type_info['impact_weights']['president']
            elif 'vice' in role or 'vp' in role:
                base_score = type_info['impact_weights']['vice_president']
            elif 'lead' in role or 'head' in role:
                base_score = type_info['impact_weights']['lead']
            elif 'coordinator' in role or 'organizer' in role:
                base_score = type_info['impact_weights']['coordinator']
            else:
                base_score = type_info['impact_weights']['member']
            
            # Duration bonus
            if activity.get('start_date') and activity.get('end_date'):
                duration_months = self._calculate_duration_months(
                    activity['start_date'], 
                    activity.get('end_date', 'Present')
                )
                if duration_months >= 12:
                    base_score = min(100, base_score + 10)
                elif duration_months >= 6:
                    base_score = min(100, base_score + 5)
        
        elif activity_type == 'freelance':
            # Count total freelance projects to determine tier
            # For now, use description or estimate
            base_score = 70  # Default mid-range
            
            if activity.get('earnings'):
                earnings_str = str(activity['earnings']).lower()
                if any(char.isdigit() for char in earnings_str):
                    # Extract number
                    earnings = int(re.sub(r'[^\d]', '', earnings_str[:6]))
                    if earnings >= 5000:
                        base_score = 85
                    elif earnings >= 2000:
                        base_score = 75
                    elif earnings >= 500:
                        base_score = 65
        
        elif activity_type == 'volunteer':
            hours = activity.get('hours', 0)
            try:
                hours = int(hours)
                if hours >= 100:
                    base_score = type_info['impact_weights']['100+']
                elif hours >= 50:
                    base_score = type_info['impact_weights']['50-99']
                elif hours >= 20:
                    base_score = type_info['impact_weights']['20-49']
                else:
                    base_score = type_info['impact_weights']['1-19']
            except:
                base_score = 60
        
        elif activity_type == 'speaking':
            audience = activity.get('audience_size', 0)
            try:
                audience = int(audience)
                if audience >= 500:
                    base_score = type_info['impact_weights']['500+']
                elif audience >= 200:
                    base_score = type_info['impact_weights']['200-499']
                elif audience >= 50:
                    base_score = type_info['impact_weights']['50-199']
                else:
                    base_score = type_info['impact_weights']['1-49']
            except:
                base_score = 65
        
        return min(100, base_score)
    
    def calculate_credibility_score(self, activity):
        """Calculate credibility/proof score (0-100)"""
        score = 60  # Base score for manual entry
        
        proof_url = activity.get('proof_url', '')
        
        if proof_url:
            proof_lower = proof_url.lower()
            
            # High credibility sources
            if any(domain in proof_lower for domain in ['devpost.com', 'github.com', 'linkedin.com']):
                score = 100
            # Medium credibility sources
            elif any(domain in proof_lower for domain in ['youtube.com', 'medium.com', 'twitter.com']):
                score = 85
            # Other URLs
            else:
                score = 70
        
        return score
    
    def extract_skills_from_activity(self, activity):
        """Extract skills from activity description and tech stack"""
        skills = set()
        
        # Get relevant text fields
        text_fields = [
            activity.get('tech_stack', ''),
            activity.get('description', ''),
            activity.get('project_name', ''),
            activity.get('topic', '')
        ]
        
        combined_text = ' '.join(str(field) for field in text_fields).lower()
        
        # Extract skills
        for tech in self.TECH_KEYWORDS:
            if tech in combined_text:
                skills.add(tech.title())
        
        return list(skills)
    
    def _calculate_duration_months(self, start_date, end_date):
        """Calculate duration in months between two dates"""
        try:
            if isinstance(start_date, str):
                start = datetime.strptime(start_date, '%Y-%m-%d')
            else:
                start = start_date
            
            if end_date == 'Present' or end_date is None:
                end = datetime.now()
            elif isinstance(end_date, str):
                end = datetime.strptime(end_date, '%Y-%m-%d')
            else:
                end = end_date
            
            delta = end - start
            return delta.days / 30
        except:
            return 0
    
    def detect_github_activities(self, github_data):
        """Detect hackathon projects and activities from GitHub"""
        activities = []
        
        if 'error' in github_data:
            return activities
        
        # Check top repos for hackathon indicators
        for repo in github_data.get('top_repos', [])[:10]:
            name = repo.get('name', '').lower()
            description = (repo.get('description') or '').lower()
            
            # Detect hackathon projects
            hackathon_keywords = ['hackathon', 'hack', 'submission', 'devpost']
            if any(keyword in name or keyword in description for keyword in hackathon_keywords):
                activity = {
                    'type': 'hackathon',
                    'project_name': repo.get('name', 'Unknown'),
                    'name': 'Hackathon Project',
                    'description': repo.get('description', 'No description'),
                    'tech_stack': repo.get('language', 'Unknown'),
                    'proof_url': repo.get('url', ''),
                    'date': 'Unknown',
                    'position': 'Participant',
                    'source': 'GitHub Detection',
                    'detected': True
                }
                activities.append(activity)
        
        return activities
    
    def scrape_devpost_profile(self, devpost_username):
        """
        Scrape Devpost profile for hackathon submissions
        Note: This is a simplified version - actual implementation may need Devpost API
        """
        activities = []
        
        try:
            url = f"https://devpost.com/{devpost_username}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                # Basic parsing - in real implementation, use BeautifulSoup
                content = response.text.lower()
                
                # Count hackathon mentions
                hackathon_count = content.count('hackathon')
                
                if hackathon_count > 0:
                    activities.append({
                        'type': 'hackathon',
                        'name': 'Devpost Hackathons',
                        'description': f'Found {hackathon_count} hackathon mentions on Devpost',
                        'proof_url': url,
                        'source': 'Devpost',
                        'detected': True,
                        'position': 'Participant'
                    })
        except:
            pass
        
        return activities
    
    def calculate_overall_metrics(self, activities):
        """Calculate overall activity metrics"""
        if not activities:
            return {
                'impact_score': 0,
                'diversity_score': 0,
                'activity_level': 'Inactive',
                'total_activities': 0,
                'by_type': {},
                'recent_activities': 0,
                'proof_percentage': 0
            }
        
        # Count by type
        type_counts = Counter(act.get('type', 'unknown') for act in activities)
        
        # Calculate average impact
        impact_scores = [self.calculate_impact_score(act) for act in activities]
        avg_impact = sum(impact_scores) / len(impact_scores) if impact_scores else 0
        
        # Calculate diversity (0-100)
        diversity = (len(type_counts) / len(self.ACTIVITY_TYPES)) * 100
        
        # Count recent activities (last 6 months)
        recent_count = 0
        for act in activities:
            date_str = act.get('date', '')
            if date_str and date_str != 'Unknown':
                try:
                    act_date = datetime.strptime(date_str, '%Y-%m-%d')
                    if (datetime.now() - act_date).days <= 180:
                        recent_count += 1
                except:
                    pass
        
        # Calculate activity level
        if recent_count >= 3:
            activity_level = 'Very Active'
        elif recent_count >= 2:
            activity_level = 'Active'
        elif recent_count >= 1:
            activity_level = 'Moderately Active'
        else:
            activity_level = 'Less Active'
        
        # Proof percentage
        with_proof = sum(1 for act in activities if act.get('proof_url'))
        proof_percentage = (with_proof / len(activities)) * 100 if activities else 0
        
        return {
            'impact_score': round(avg_impact),
            'diversity_score': round(diversity),
            'activity_level': activity_level,
            'total_activities': len(activities),
            'by_type': dict(type_counts),
            'recent_activities': recent_count,
            'proof_percentage': round(proof_percentage)
        }
    
    def get_activity_summary(self, activities):
        """Generate activity summary for display"""
        metrics = self.calculate_overall_metrics(activities)
        
        # Group activities by type
        grouped = defaultdict(list)
        for act in activities:
            grouped[act.get('type', 'unknown')].append(act)
        
        # Extract all skills
        all_skills = set()
        for act in activities:
            skills = self.extract_skills_from_activity(act)
            all_skills.update(skills)
        
        # Count achievements
        achievements = {
            'hackathon_wins': 0,
            'leadership_roles': 0,
            'total_volunteer_hours': 0,
            'conference_talks': 0
        }
        
        for act in activities:
            if act.get('type') == 'hackathon':
                position = act.get('position', '').lower()
                if 'winner' in position or '1st' in position:
                    achievements['hackathon_wins'] += 1
            
            elif act.get('type') == 'club':
                role = act.get('role', '').lower()
                if any(word in role for word in ['president', 'lead', 'head', 'vp']):
                    achievements['leadership_roles'] += 1
            
            elif act.get('type') == 'volunteer':
                try:
                    hours = int(act.get('hours', 0))
                    achievements['total_volunteer_hours'] += hours
                except:
                    pass
            
            elif act.get('type') == 'speaking':
                achievements['conference_talks'] += 1
        
        return {
            'metrics': metrics,
            'grouped': dict(grouped),
            'skills': list(all_skills),
            'achievements': achievements
        }


def format_activity_for_display(activity, activity_type_info):
    """Format activity data for nice display"""
    emoji = activity_type_info.get('emoji', '📌')
    name = activity.get('name') or activity.get('project_name') or activity.get('organization', 'Activity')
    
    return {
        'title': f"{emoji} {name}",
        'activity': activity,
        'type_info': activity_type_info
    }


# Initialize global tracker
_tracker = ActivityTracker()

def get_activity_tracker():
    """Get global activity tracker instance"""
    return _tracker
