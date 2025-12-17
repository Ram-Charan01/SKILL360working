"""
Internship Matcher - ML-based internship matching with student profile bonuses
"""
from typing import List, Dict, Tuple
from collections import Counter
import re

class InternshipMatcher:
    """Match student profiles with internships using ML and bonus scoring"""
    
    def __init__(self):
        self.skill_weights = {
            'exact_match': 1.0,
            'partial_match': 0.5,
            'related_match': 0.3
        }
    
    def match_internships(self, student_profile: Dict, internships: List[Dict], 
                         fit_classifier=None) -> List[Dict]:
        """
        Match student profile with internships and calculate fit scores
        
        Args:
            student_profile: Dict with resume_text, skills, activities, github_data
            internships: List of internship dictionaries
            fit_classifier: Optional ML classifier (predict_fit function)
            
        Returns:
            List of internships with fit_score added, sorted by score
        """
        matched_internships = []
        
        for internship in internships:
            # Calculate base fit score
            base_score = self._calculate_base_fit(student_profile, internship, fit_classifier)
            
            # Calculate skill match percentage
            skill_match = self._calculate_skill_match(
                student_profile.get('skills', []),
                internship.get('skills_required', [])
            )
            
            # Apply student bonuses (hackathons, activities, github)
            bonus_score = self._calculate_student_bonuses(
                student_profile.get('activities', []),
                student_profile.get('github_data', {})
            )
            
            # Calculate final score (weighted combination)
            final_score = (
                base_score * 0.40 +       # ML model: 40%
                skill_match * 0.30 +       # Skill match: 30%
                bonus_score * 0.30         # Student bonuses: 30%
            )
            
            # Add match details
            internship_copy = internship.copy()
            internship_copy['fit_score'] = min(100, round(final_score))
            internship_copy['skill_match_percentage'] = round(skill_match)
            internship_copy['matched_skills'] = self._get_matched_skills(
                student_profile.get('skills', []),
                internship.get('skills_required', [])
            )
            internship_copy['missing_skills'] = self._get_missing_skills(
                student_profile.get('skills', []),
                internship.get('skills_required', [])
            )
            internship_copy['bonus_points'] = round(bonus_score)
            internship_copy['match_reasons'] = self._generate_match_reasons(
                student_profile, internship_copy, skill_match, bonus_score
            )
            
            matched_internships.append(internship_copy)
        
        # Sort by fit score (descending)
        matched_internships.sort(key=lambda x: x['fit_score'], reverse=True)
        
        return matched_internships
    
    def _calculate_base_fit(self, student_profile: Dict, internship: Dict, 
                           fit_classifier) -> float:
        """
        Calculate base fit score using ML model or fallback algorithm
        
        Returns:
            Score between 0-100
        """
        if fit_classifier:
            try:
                # Use existing ML model
                resume_text = student_profile.get('resume_text', '')
                internship_desc = f"{internship.get('title', '')} {internship.get('description', '')}"
                
                # predict_fit returns (prediction, confidence)
                prediction, confidence = fit_classifier(resume_text, internship_desc)
                
                # Convert prediction to score
                if prediction == "Good Fit":
                    return 70 + (confidence * 30)  # 70-100
                elif prediction == "Potential Fit":
                    return 40 + (confidence * 30)  # 40-70
                else:
                    return confidence * 40  # 0-40
            except Exception as e:
                print(f"ML model error: {e}")
        
        # Fallback: Simple text matching
        return self._simple_text_match(student_profile, internship)
    
    def _simple_text_match(self, student_profile: Dict, internship: Dict) -> float:
        """Simple text-based matching as fallback"""
        resume_text = student_profile.get('resume_text', '').lower()
        internship_text = f"{internship.get('title', '')} {internship.get('description', '')}".lower()
        
        # Extract keywords from internship
        keywords = set(re.findall(r'\b\w+\b', internship_text))
        keywords = {k for k in keywords if len(k) > 3}  # Filter short words
        
        # Count matches in resume
        matches = sum(1 for keyword in keywords if keyword in resume_text)
        
        # Calculate score
        score = (matches / len(keywords)) * 100 if keywords else 50
        
        return min(100, score)
    
    def _calculate_skill_match(self, student_skills: List[str], 
                               required_skills: List[str]) -> float:
        """
        Calculate skill match percentage
        
        Returns:
            Score between 0-100
        """
        if not required_skills:
            return 70  # Default if no skills specified
        
        student_skills_lower = [s.lower() for s in student_skills]
        required_skills_lower = [s.lower() for s in required_skills]
        
        matched = 0
        for req_skill in required_skills_lower:
            if req_skill in student_skills_lower:
                matched += 1
            else:
                # Check for partial matches
                for student_skill in student_skills_lower:
                    if req_skill in student_skill or student_skill in req_skill:
                        matched += 0.5
                        break
        
        percentage = (matched / len(required_skills)) * 100
        return min(100, percentage)
    
    def _calculate_student_bonuses(self, activities: List[Dict], 
                                   github_data: Dict) -> float:
        """
        Calculate bonus points based on extracurricular activities and GitHub
        
        Returns:
            Bonus score between 0-100
        """
        bonus = 0
        
        # Activity bonuses
        if activities:
            for activity in activities:
                activity_type = activity.get('type', '')
                
                # Hackathon bonuses
                if activity_type == 'hackathon':
                    position = activity.get('position', '').lower()
                    if 'winner' in position or '1st' in position:
                        bonus += 15  # Winner: +15
                    elif 'top' in position or 'finalist' in position:
                        bonus += 10  # Finalist: +10
                    else:
                        bonus += 5   # Participant: +5
                
                # Leadership bonuses
                elif activity_type == 'club':
                    role = activity.get('role', '').lower()
                    if 'president' in role or 'lead' in role:
                        bonus += 10  # Leadership: +10
                    else:
                        bonus += 5   # Member: +5
                
                # Project bonuses
                elif activity_type == 'freelance':
                    bonus += 8  # Freelance project: +8
                
                # Volunteer bonus
                elif activity_type == 'volunteer':
                    hours = activity.get('hours', 0)
                    if hours >= 50:
                        bonus += 5
                
                # Speaking bonus
                elif activity_type == 'speaking':
                    bonus += 7
        
        # GitHub bonuses
        if github_data and 'error' not in github_data:
            profile = github_data.get('profile', {})
            
            # Public repos
            public_repos = profile.get('public_repos', 0)
            if public_repos >= 20:
                bonus += 10
            elif public_repos >= 10:
                bonus += 7
            elif public_repos >= 5:
                bonus += 4
            
            # Followers (community engagement)
            followers = profile.get('followers', 0)
            if followers >= 100:
                bonus += 8
            elif followers >= 50:
                bonus += 5
            elif followers >= 10:
                bonus += 3
            
            # Top repos with stars
            top_repos = github_data.get('top_repos', [])
            total_stars = sum(repo.get('stars', 0) for repo in top_repos[:5])
            if total_stars >= 100:
                bonus += 10
            elif total_stars >= 50:
                bonus += 7
            elif total_stars >= 10:
                bonus += 4
        
        return min(100, bonus)
    
    def _get_matched_skills(self, student_skills: List[str], 
                           required_skills: List[str]) -> List[str]:
        """Get list of matched skills"""
        student_skills_lower = {s.lower(): s for s in student_skills}
        matched = []
        
        for req_skill in required_skills:
            req_lower = req_skill.lower()
            if req_lower in student_skills_lower:
                matched.append(req_skill)
            else:
                # Check partial match
                for student_lower, student_skill in student_skills_lower.items():
                    if req_lower in student_lower or student_lower in req_lower:
                        matched.append(req_skill)
                        break
        
        return matched
    
    def _get_missing_skills(self, student_skills: List[str], 
                           required_skills: List[str]) -> List[str]:
        """Get list of missing skills"""
        matched = self._get_matched_skills(student_skills, required_skills)
        matched_lower = {s.lower() for s in matched}
        
        missing = []
        for req_skill in required_skills:
            if req_skill.lower() not in matched_lower:
                missing.append(req_skill)
        
        return missing
    
    def _generate_match_reasons(self, student_profile: Dict, internship: Dict,
                               skill_match: float, bonus_score: float) -> List[str]:
        """Generate human-readable match reasons"""
        reasons = []
        
        # Skill match reason
        matched_count = len(internship.get('matched_skills', []))
        required_count = len(internship.get('skills_required', []))
        if matched_count > 0:
            reasons.append(f"✅ {matched_count}/{required_count} required skills matched")
        
        # Activity bonuses
        activities = student_profile.get('activities', [])
        hackathon_wins = sum(1 for a in activities if a.get('type') == 'hackathon' and 
                            ('winner' in a.get('position', '').lower() or '1st' in a.get('position', '').lower()))
        if hackathon_wins > 0:
            reasons.append(f"🏆 +15% bonus: {hackathon_wins} hackathon win(s)")
        
        leadership_roles = sum(1 for a in activities if a.get('type') == 'club' and
                              ('president' in a.get('role', '').lower() or 'lead' in a.get('role', '').lower()))
        if leadership_roles > 0:
            reasons.append(f"👥 +10% bonus: {leadership_roles} leadership role(s)")
        
        # GitHub bonus
        github_data = student_profile.get('github_data', {})
        if github_data and 'error' not in github_data:
            repos = github_data.get('profile', {}).get('public_repos', 0)
            if repos >= 10:
                reasons.append(f"💻 +7% bonus: {repos} public GitHub repositories")
        
        # Location match
        student_location = student_profile.get('location', '')
        if student_location and student_location.lower() in internship.get('location', '').lower():
            reasons.append(f"📍 Location match: {internship['location']}")
        elif internship.get('remote'):
            reasons.append("🌐 Remote position available")
        
        # Experience level match
        if internship.get('experience_level') == 'Intern':
            reasons.append("🎓 Entry-level position suitable for students")
        
        return reasons[:5]  # Return top 5 reasons
    
    def filter_by_preferences(self, internships: List[Dict], preferences: Dict) -> List[Dict]:
        """
        Filter internships based on student preferences
        
        Args:
            internships: List of internship dicts
            preferences: Dict with location, duration, stipend_min, remote_only, tech_stack
            
        Returns:
            Filtered list of internships
        """
        filtered = internships.copy()
        
        # Location filter
        location_pref = preferences.get('location', '')
        if location_pref and location_pref != 'All':
            filtered = [i for i in filtered if 
                       location_pref.lower() in i.get('location', '').lower() or 
                       i.get('remote', False)]
        
        # Remote only filter
        if preferences.get('remote_only', False):
            filtered = [i for i in filtered if i.get('remote', False)]
        
        # Duration filter
        duration_pref = preferences.get('duration', '')
        if duration_pref and duration_pref != 'Any':
            filtered = [i for i in filtered if duration_pref in i.get('duration', '')]
        
        # Stipend filter
        stipend_min = preferences.get('stipend_min', 0)
        if stipend_min > 0:
            filtered = [i for i in filtered if 
                       self._extract_stipend_amount(i.get('stipend', '')) >= stipend_min]
        
        # Tech stack filter
        tech_stack = preferences.get('tech_stack', [])
        if tech_stack:
            filtered = [i for i in filtered if 
                       any(tech.lower() in ' '.join(i.get('skills_required', [])).lower() 
                           for tech in tech_stack)]
        
        return filtered
    
    def _extract_stipend_amount(self, stipend_str: str) -> int:
        """Extract numeric stipend amount from string"""
        try:
            # Extract numbers from string
            numbers = re.findall(r'\d+[,\d]*', stipend_str)
            if numbers:
                amount = int(numbers[0].replace(',', ''))
                return amount
        except:
            pass
        return 0


# Global instance
_matcher = None

def get_internship_matcher():
    """Get global matcher instance"""
    global _matcher
    if _matcher is None:
        _matcher = InternshipMatcher()
    return _matcher
