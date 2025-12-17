"""
Holistic Career Score Calculator
Comprehensive scoring system combining all career factors (0-1000 points)
Like a credit score for your professional profile
"""
from typing import Dict, List, Tuple
from datetime import datetime, timedelta
import json
import os

class CareerScoreCalculator:
    """Calculate comprehensive career score from multiple data sources"""
    
    # Component weights (must sum to 100%)
    WEIGHTS = {
        'resume_quality': 0.15,      # 150 points max
        'skills_portfolio': 0.20,    # 200 points max
        'project_portfolio': 0.15,   # 150 points max
        'certifications': 0.10,      # 100 points max
        'activities': 0.20,          # 200 points max
        'interview_readiness': 0.10, # 100 points max
        'career_trajectory': 0.10    # 100 points max
    }
    
    # Score ranges and labels
    SCORE_LABELS = [
        (900, 1000, "🏆 Elite Professional", "Top 1% - Industry leader"),
        (800, 899, "⭐ Exceptional", "Top 5% - Highly sought after"),
        (700, 799, "💎 Strong Candidate", "Top 15% - Competitive profile"),
        (600, 699, "✅ Good Profile", "Top 35% - Solid candidate"),
        (500, 599, "📈 Developing", "Top 60% - Growing steadily"),
        (400, 499, "🔨 Building Foundation", "Working on basics"),
        (0, 399, "🌱 Getting Started", "Early career stage")
    ]
    
    # High-value skills (in-demand tech)
    HIGH_VALUE_SKILLS = [
        'machine learning', 'deep learning', 'ai', 'artificial intelligence',
        'aws', 'azure', 'gcp', 'cloud', 'kubernetes', 'docker',
        'react', 'node.js', 'typescript', 'python', 'go', 'rust',
        'blockchain', 'web3', 'solidity', 'distributed systems',
        'microservices', 'devops', 'ci/cd', 'tensorflow', 'pytorch'
    ]
    
    def __init__(self):
        self.score_history_file = 'career_score_history.json'
    
    def calculate_career_score(self, profile_data: Dict) -> Dict:
        """
        Calculate holistic career score from all available data
        
        Args:
            profile_data: Dict containing:
                - resume_data: {ats_score, skills, text}
                - github_data: {profile, top_repos, portfolio_analysis}
                - certificates: [{cert_data}]
                - activities: [{activity_data}]
                - interview_data: {evaluations, readiness_score}
                - progress_data: {sessions, achievements}
                
        Returns:
            Dict with total_score, component_scores, label, recommendations
        """
        components = {}
        
        # 1. Resume Quality (150 points)
        components['resume_quality'] = self._calculate_resume_score(
            profile_data.get('resume_data', {})
        )
        
        # 2. Skills Portfolio (200 points)
        components['skills_portfolio'] = self._calculate_skills_score(
            profile_data.get('resume_data', {}),
            profile_data.get('github_data', {}),
            profile_data.get('activities', [])
        )
        
        # 3. Project Portfolio (150 points)
        components['project_portfolio'] = self._calculate_projects_score(
            profile_data.get('github_data', {}),
            profile_data.get('portfolio_analysis', {})
        )
        
        # 4. Certifications (100 points)
        components['certifications'] = self._calculate_certifications_score(
            profile_data.get('certificates', [])
        )
        
        # 5. Activities & Achievements (200 points)
        components['activities'] = self._calculate_activities_score(
            profile_data.get('activities', []),
            profile_data.get('activity_summary', {})
        )
        
        # 6. Interview Readiness (100 points)
        components['interview_readiness'] = self._calculate_interview_score(
            profile_data.get('interview_data', {})
        )
        
        # 7. Career Trajectory (100 points)
        components['career_trajectory'] = self._calculate_trajectory_score(
            profile_data.get('progress_data', {}),
            profile_data.get('activities', [])
        )
        
        # Calculate total score
        total_score = sum(components.values())
        
        # Get label and percentile
        label, description = self._get_score_label(total_score)
        percentile = self._calculate_percentile(total_score)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(components, total_score)
        
        # Calculate next milestone
        next_milestone = self._calculate_next_milestone(total_score, components)
        
        # Save to history
        self._save_to_history(total_score, components)
        
        # Get score history
        history = self._load_history()
        
        return {
            'total_score': round(total_score),
            'max_score': 1000,
            'label': label,
            'description': description,
            'percentile': percentile,
            'components': {
                key: {
                    'score': round(value),
                    'max': round(self.WEIGHTS[key] * 1000),
                    'percentage': round((value / (self.WEIGHTS[key] * 1000)) * 100)
                }
                for key, value in components.items()
            },
            'recommendations': recommendations,
            'next_milestone': next_milestone,
            'history': history[-10:],  # Last 10 scores
            'trend': self._calculate_trend(history)
        }
    
    def _calculate_resume_score(self, resume_data: Dict) -> float:
        """Calculate resume quality score (max 150)"""
        max_score = self.WEIGHTS['resume_quality'] * 1000
        score = 0
        
        # ATS Score (100 points scaled to 67% of max)
        ats_score = resume_data.get('ats_score', 0)
        score += (ats_score / 100) * (max_score * 0.67)
        
        # Completeness (20% of max)
        has_skills = len(resume_data.get('skills', [])) > 0
        has_text = len(resume_data.get('text', '')) > 100
        completeness = (has_skills + has_text) / 2
        score += completeness * (max_score * 0.20)
        
        # Content Quality (13% of max)
        text = resume_data.get('text', '').lower()
        quality_indicators = [
            'experience' in text or 'work' in text,
            'education' in text,
            'project' in text or 'built' in text,
            len(text) > 500
        ]
        quality = sum(quality_indicators) / len(quality_indicators)
        score += quality * (max_score * 0.13)
        
        return min(max_score, score)
    
    def _calculate_skills_score(self, resume_data: Dict, github_data: Dict, 
                                activities: List[Dict]) -> float:
        """Calculate skills portfolio score (max 200)"""
        max_score = self.WEIGHTS['skills_portfolio'] * 1000
        score = 0
        
        # Collect all skills
        all_skills = set()
        all_skills.update([s.lower() for s in resume_data.get('skills', [])])
        
        # Add skills from GitHub
        if github_data:
            for repo in github_data.get('top_repos', [])[:10]:
                lang = repo.get('language', '').lower()
                if lang:
                    all_skills.add(lang)
        
        # Add skills from activities
        for activity in activities:
            activity_skills = activity.get('skills', [])
            all_skills.update([s.lower() for s in activity_skills])
        
        # Skills count (30% of max)
        skill_count = len(all_skills)
        if skill_count >= 50:
            count_score = max_score * 0.30
        elif skill_count >= 30:
            count_score = max_score * 0.23
        elif skill_count >= 15:
            count_score = max_score * 0.15
        else:
            count_score = (skill_count / 15) * (max_score * 0.15)
        score += count_score
        
        # Skill diversity (20% of max)
        categories = self._categorize_skills(all_skills)
        diversity = min(len(categories) / 5, 1.0)  # 5 categories max
        score += diversity * (max_score * 0.20)
        
        # High-value skills (25% of max)
        high_value_count = sum(1 for skill in all_skills if skill in self.HIGH_VALUE_SKILLS)
        high_value_score = min(high_value_count / 10, 1.0) * (max_score * 0.25)
        score += high_value_score
        
        # Proof-backed skills (25% of max)
        proof_backed = len(activities) + len(github_data.get('top_repos', [])[:5])
        proof_score = min(proof_backed / 10, 1.0) * (max_score * 0.25)
        score += proof_score
        
        return min(max_score, score)
    
    def _calculate_projects_score(self, github_data: Dict, 
                                  portfolio_analysis: Dict) -> float:
        """Calculate project portfolio score (max 150)"""
        max_score = self.WEIGHTS['project_portfolio'] * 1000
        score = 0
        
        if not github_data or 'error' in github_data:
            return 0
        
        # Portfolio strength from analysis (53% of max)
        if portfolio_analysis:
            strength = portfolio_analysis.get('portfolio_strength', 0)
            score += (strength / 100) * (max_score * 0.53)
        
        # GitHub metrics (27% of max)
        profile = github_data.get('profile', {})
        repos = profile.get('public_repos', 0)
        repo_score = min(repos / 30, 1.0) * (max_score * 0.27)
        score += repo_score
        
        # Project impact - stars/forks (20% of max)
        top_repos = github_data.get('top_repos', [])[:5]
        total_stars = sum(r.get('stars', 0) for r in top_repos)
        total_forks = sum(r.get('forks', 0) for r in top_repos)
        impact = min((total_stars + total_forks * 2) / 100, 1.0)
        score += impact * (max_score * 0.20)
        
        return min(max_score, score)
    
    def _calculate_certifications_score(self, certificates: List[Dict]) -> float:
        """Calculate certifications score (max 100)"""
        max_score = self.WEIGHTS['certifications'] * 1000
        score = 0
        
        if not certificates:
            return 0
        
        # Certificate count (40% of max)
        cert_count = len(certificates)
        if cert_count >= 5:
            count_score = max_score * 0.40
        elif cert_count >= 3:
            count_score = max_score * 0.30
        elif cert_count >= 1:
            count_score = max_score * 0.20
        else:
            count_score = 0
        score += count_score
        
        # Average credibility (30% of max)
        avg_credibility = sum(c.get('credibility_score', 60) for c in certificates) / len(certificates)
        score += (avg_credibility / 100) * (max_score * 0.30)
        
        # Platform prestige (30% of max)
        prestige_platforms = ['aws', 'google', 'microsoft', 'azure', 'gcp', 'coursera', 'edx']
        prestige_count = sum(1 for c in certificates 
                            if any(p in c.get('platform', '').lower() for p in prestige_platforms))
        prestige_score = min(prestige_count / 3, 1.0) * (max_score * 0.30)
        score += prestige_score
        
        return min(max_score, score)
    
    def _calculate_activities_score(self, activities: List[Dict], 
                                   activity_summary: Dict) -> float:
        """Calculate activities & achievements score (max 200)"""
        max_score = self.WEIGHTS['activities'] * 1000
        score = 0
        
        if not activities:
            return 0
        
        # Activity impact score (50% of max)
        if activity_summary:
            impact = activity_summary.get('metrics', {}).get('impact_score', 0)
            score += (impact / 100) * (max_score * 0.50)
        
        # Specific achievements (35% of max)
        achievements = activity_summary.get('achievements', {})
        
        hackathon_wins = achievements.get('hackathon_wins', 0)
        score += min(hackathon_wins * 15, 45)  # 15 pts each, max 45
        
        leadership_roles = achievements.get('leadership_roles', 0)
        score += min(leadership_roles * 10, 30)  # 10 pts each, max 30
        
        conference_talks = achievements.get('conference_talks', 0)
        score += min(conference_talks * 7, 21)  # 7 pts each, max 21
        
        # Diversity bonus (15% of max)
        if activity_summary:
            diversity = activity_summary.get('metrics', {}).get('diversity_score', 0)
            score += (diversity / 100) * (max_score * 0.15)
        
        return min(max_score, score)
    
    def _calculate_interview_score(self, interview_data: Dict) -> float:
        """Calculate interview readiness score (max 100)"""
        max_score = self.WEIGHTS['interview_readiness'] * 1000
        score = 0
        
        evaluations = interview_data.get('evaluations', [])
        
        if not evaluations:
            return 0
        
        # Practice sessions (40% of max)
        session_count = len(evaluations)
        session_score = min(session_count / 8, 1.0) * (max_score * 0.40)
        score += session_score
        
        # Answer quality (40% of max)
        avg_score = sum(e.get('overall_score', 0) for e in evaluations) / len(evaluations)
        score += (avg_score / 100) * (max_score * 0.40)
        
        # Readiness level (20% of max)
        readiness_score = interview_data.get('readiness_score', 0)
        score += (readiness_score / 100) * (max_score * 0.20)
        
        return min(max_score, score)
    
    def _calculate_trajectory_score(self, progress_data: Dict, 
                                   activities: List[Dict]) -> float:
        """Calculate career trajectory score (max 100)"""
        max_score = self.WEIGHTS['career_trajectory'] * 1000
        score = 0
        
        # Recent activity (30% of max)
        recent_activities = [a for a in activities 
                           if self._is_recent(a.get('date') or a.get('added_date', ''))]
        recent_score = min(len(recent_activities) / 3, 1.0) * (max_score * 0.30)
        score += recent_score
        
        # Learning progress (30% of max)
        sessions = progress_data.get('total_sessions', 0)
        learning_score = min(sessions / 10, 1.0) * (max_score * 0.30)
        score += learning_score
        
        # Achievement growth (20% of max)
        achievements = progress_data.get('achievements_count', 0)
        achievement_score = min(achievements / 15, 1.0) * (max_score * 0.20)
        score += achievement_score
        
        # Consistency (20% of max)
        streak = progress_data.get('streak_days', 0)
        consistency_score = min(streak / 30, 1.0) * (max_score * 0.20)
        score += consistency_score
        
        return min(max_score, score)
    
    def _categorize_skills(self, skills: set) -> set:
        """Categorize skills into tech categories"""
        categories = set()
        
        skill_categories = {
            'programming': ['python', 'java', 'javascript', 'c++', 'go', 'rust', 'typescript'],
            'web': ['react', 'angular', 'vue', 'html', 'css', 'node.js', 'django', 'flask'],
            'data': ['sql', 'mongodb', 'postgresql', 'redis', 'elasticsearch'],
            'cloud': ['aws', 'azure', 'gcp', 'cloud', 'docker', 'kubernetes'],
            'ai_ml': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn']
        }
        
        for skill in skills:
            for category, keywords in skill_categories.items():
                if any(keyword in skill for keyword in keywords):
                    categories.add(category)
        
        return categories
    
    def _is_recent(self, date_str: str) -> bool:
        """Check if date is within last 3 months"""
        if not date_str:
            return False
        
        try:
            if 'Present' in date_str or 'Current' in date_str:
                return True
            
            date = datetime.fromisoformat(date_str[:10])
            return (datetime.now() - date).days <= 90
        except:
            return False
    
    def _get_score_label(self, score: float) -> Tuple[str, str]:
        """Get label and description for score"""
        for min_score, max_score, label, description in self.SCORE_LABELS:
            if min_score <= score <= max_score:
                return label, description
        return self.SCORE_LABELS[-1][2], self.SCORE_LABELS[-1][3]
    
    def _calculate_percentile(self, score: float) -> int:
        """Estimate percentile based on score"""
        if score >= 900:
            return 99
        elif score >= 800:
            return 95
        elif score >= 700:
            return 85
        elif score >= 600:
            return 65
        elif score >= 500:
            return 40
        elif score >= 400:
            return 20
        else:
            return 10
    
    def _generate_recommendations(self, components: Dict, total_score: float) -> List[Dict]:
        """Generate actionable recommendations to improve score"""
        recommendations = []
        max_scores = {k: self.WEIGHTS[k] * 1000 for k in components.keys()}
        
        # Find weakest components
        gaps = []
        for component, score in components.items():
            max_score = max_scores[component]
            percentage = (score / max_score) * 100
            gap = max_score - score
            gaps.append((component, gap, percentage))
        
        # Sort by gap (descending)
        gaps.sort(key=lambda x: x[1], reverse=True)
        
        # Generate recommendations for top 3 gaps
        for component, gap, percentage in gaps[:3]:
            if percentage < 80:  # Only recommend if below 80%
                rec = self._get_component_recommendation(component, gap, percentage)
                if rec:
                    recommendations.append(rec)
        
        return recommendations[:5]  # Return top 5
    
    def _get_component_recommendation(self, component: str, gap: float, 
                                     percentage: float) -> Dict:
        """Get specific recommendation for component"""
        recommendations_map = {
            'resume_quality': {
                'title': 'Improve Resume Quality',
                'actions': [
                    'Add more industry-specific keywords',
                    'Include quantifiable achievements',
                    'Optimize for ATS compatibility'
                ],
                'impact': f'+{min(int(gap * 0.5), 30)} points',
                'difficulty': 'Easy'
            },
            'skills_portfolio': {
                'title': 'Expand Skills Portfolio',
                'actions': [
                    'Learn in-demand skills (AI, Cloud, etc.)',
                    'Add 10+ more technical skills',
                    'Get proof through projects/certifications'
                ],
                'impact': f'+{min(int(gap * 0.4), 40)} points',
                'difficulty': 'Medium'
            },
            'project_portfolio': {
                'title': 'Build Project Portfolio',
                'actions': [
                    'Create 3-5 GitHub projects',
                    'Contribute to open source',
                    'Build complex, production-ready projects'
                ],
                'impact': f'+{min(int(gap * 0.6), 50)} points',
                'difficulty': 'Medium'
            },
            'certifications': {
                'title': 'Get Certified',
                'actions': [
                    'Complete 2-3 professional certifications',
                    'Focus on AWS, Google Cloud, or Azure',
                    'Add LinkedIn Learning or Coursera certificates'
                ],
                'impact': f'+{min(int(gap * 0.7), 35)} points',
                'difficulty': 'Easy'
            },
            'activities': {
                'title': 'Boost Extracurricular Activities',
                'actions': [
                    'Participate in hackathons (try to win!)',
                    'Take leadership roles in clubs',
                    'Speak at conferences or meetups'
                ],
                'impact': f'+{min(int(gap * 0.5), 45)} points',
                'difficulty': 'Hard'
            },
            'interview_readiness': {
                'title': 'Practice Interviews',
                'actions': [
                    'Complete 5+ interview practice sessions',
                    'Focus on improving answer quality',
                    'Record and review your responses'
                ],
                'impact': f'+{min(int(gap * 0.6), 25)} points',
                'difficulty': 'Easy'
            },
            'career_trajectory': {
                'title': 'Show Consistent Growth',
                'actions': [
                    'Stay active with recent projects',
                    'Complete courses regularly',
                    'Maintain a 30-day learning streak'
                ],
                'impact': f'+{min(int(gap * 0.4), 20)} points',
                'difficulty': 'Easy'
            }
        }
        
        return recommendations_map.get(component)
    
    def _calculate_next_milestone(self, current_score: float, 
                                  components: Dict) -> Dict:
        """Calculate next score milestone and requirements"""
        milestones = [400, 500, 600, 700, 800, 900, 1000]
        
        next_milestone = None
        for milestone in milestones:
            if current_score < milestone:
                next_milestone = milestone
                break
        
        if not next_milestone:
            return {
                'milestone': 1000,
                'points_needed': 0,
                'label': '🏆 Maximum Achieved!'
            }
        
        points_needed = next_milestone - current_score
        label, _ = self._get_score_label(next_milestone)
        
        return {
            'milestone': next_milestone,
            'points_needed': round(points_needed),
            'label': label,
            'estimated_time': self._estimate_time_to_milestone(points_needed)
        }
    
    def _estimate_time_to_milestone(self, points_needed: float) -> str:
        """Estimate time to reach next milestone"""
        if points_needed <= 30:
            return '1-2 weeks'
        elif points_needed <= 60:
            return '1 month'
        elif points_needed <= 100:
            return '2-3 months'
        else:
            return '3-6 months'
    
    def _save_to_history(self, score: float, components: Dict) -> None:
        """Save score to history file"""
        try:
            history = self._load_history()
            
            entry = {
                'date': datetime.now().isoformat(),
                'score': round(score),
                'components': {k: round(v) for k, v in components.items()}
            }
            
            history.append(entry)
            
            # Keep last 100 entries
            history = history[-100:]
            
            with open(self.score_history_file, 'w') as f:
                json.dump(history, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def _load_history(self) -> List[Dict]:
        """Load score history"""
        try:
            if os.path.exists(self.score_history_file):
                with open(self.score_history_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading history: {e}")
        
        return []
    
    def _calculate_trend(self, history: List[Dict]) -> str:
        """Calculate score trend from history"""
        if len(history) < 2:
            return 'New'
        
        recent_scores = [h['score'] for h in history[-5:]]
        
        if len(recent_scores) < 2:
            return 'Stable'
        
        # Calculate average change
        changes = [recent_scores[i] - recent_scores[i-1] 
                  for i in range(1, len(recent_scores))]
        avg_change = sum(changes) / len(changes)
        
        if avg_change > 10:
            return '📈 Rapidly Improving'
        elif avg_change > 3:
            return '↗️ Improving'
        elif avg_change > -3:
            return '➡️ Stable'
        elif avg_change > -10:
            return '↘️ Declining'
        else:
            return '📉 Needs Attention'


# Global instance
_calculator = None

def get_career_score_calculator():
    """Get global calculator instance"""
    global _calculator
    if _calculator is None:
        _calculator = CareerScoreCalculator()
    return _calculator
