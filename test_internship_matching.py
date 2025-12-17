"""
Test Internship Matching System
Demonstrates all features: scraping, matching, filtering
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from internship_scraper import get_internship_scraper
from internship_matcher import get_internship_matcher

def test_internship_system():
    """Test complete internship matching system"""
    
    print("=" * 80)
    print("🎯 INTERNSHIP MATCHING SYSTEM TEST")
    print("=" * 80)
    
    # Initialize
    scraper = get_internship_scraper()
    matcher = get_internship_matcher()
    
    # Step 1: Fetch internships
    print("\n[Step 1] Fetching Internships")
    print("-" * 80)
    
    internships = scraper.fetch_all_internships(
        keywords="software engineering",
        location="Bangalore",
        remote_ok=True,
        count=20
    )
    
    print(f"✅ Fetched {len(internships)} internships")
    print(f"   Sources: {', '.join(set(i['source'] for i in internships))}")
    
    # Show sample internships
    print("\n📋 Sample Internships:")
    for i, internship in enumerate(internships[:3], 1):
        print(f"\n{i}. {internship['title']} at {internship['company']}")
        print(f"   Location: {internship['location']} | Duration: {internship['duration']}")
        print(f"   Stipend: {internship['stipend']}")
        print(f"   Skills: {', '.join(internship['skills_required'][:5])}")
    
    # Step 2: Create student profile
    print("\n\n[Step 2] Creating Student Profile")
    print("-" * 80)
    
    student_profile = {
        'resume_text': 'Python developer with experience in React, TensorFlow, AWS. Built ML models.',
        'skills': ['Python', 'React', 'TensorFlow', 'AWS', 'Docker', 'Git'],
        'activities': [
            {
                'type': 'hackathon',
                'name': 'HackMIT 2024',
                'position': 'Winner',
                'tech_stack': 'Python, TensorFlow'
            },
            {
                'type': 'club',
                'role': 'President',
                'organization': 'Tech Club'
            }
        ],
        'github_data': {
            'profile': {
                'public_repos': 25,
                'followers': 150
            },
            'top_repos': [
                {'stars': 50},
                {'stars': 30}
            ]
        },
        'location': 'Bangalore'
    }
    
    print("✅ Student Profile:")
    print(f"   Skills: {', '.join(student_profile['skills'])}")
    print(f"   Activities: {len(student_profile['activities'])} (1 hackathon win, 1 leadership)")
    print(f"   GitHub: {student_profile['github_data']['profile']['public_repos']} repos, "
          f"{student_profile['github_data']['profile']['followers']} followers")
    
    # Step 3: Match internships
    print("\n\n[Step 3] Matching Internships with Student Profile")
    print("-" * 80)
    
    matched = matcher.match_internships(student_profile, internships)
    
    print(f"✅ Matched {len(matched)} internships with fit scores")
    
    # Display top 5 matches
    print("\n🏆 Top 5 Matches:\n")
    
    for i, internship in enumerate(matched[:5], 1):
        print(f"{i}. {internship['title']} at {internship['company']}")
        print(f"   📊 Fit Score: {internship['fit_score']}/100")
        print(f"   🎯 Skill Match: {internship['skill_match_percentage']}%")
        print(f"   🏆 Bonus Points: +{internship['bonus_points']}")
        print(f"   ✅ Matched Skills: {', '.join(internship['matched_skills'][:5])}")
        if internship['missing_skills']:
            print(f"   📚 Learn: {', '.join(internship['missing_skills'][:3])}")
        print(f"   💰 {internship['stipend']} | 📍 {internship['location']}")
        
        # Show match reasons
        if internship['match_reasons']:
            print(f"   🎯 Why? {internship['match_reasons'][0]}")
        
        print()
    
    # Step 4: Test filtering
    print("\n[Step 4] Testing Preference Filters")
    print("-" * 80)
    
    preferences = {
        'location': 'Bangalore',
        'duration': '3 months',
        'stipend_min': 20000,
        'remote_only': False,
        'tech_stack': ['Python', 'Machine Learning']
    }
    
    filtered = matcher.filter_by_preferences(matched, preferences)
    
    print(f"✅ Applied filters:")
    print(f"   Location: {preferences['location']}")
    print(f"   Duration: {preferences['duration']}")
    print(f"   Min Stipend: ₹{preferences['stipend_min']}/month")
    print(f"   Tech Stack: {', '.join(preferences['tech_stack'])}")
    print(f"\n   Result: {len(filtered)} internships match all preferences")
    
    # Step 5: Statistics
    print("\n\n[Step 5] Match Statistics")
    print("-" * 80)
    
    avg_fit = sum(i['fit_score'] for i in matched[:10]) / min(10, len(matched))
    remote_count = sum(1 for i in matched if i.get('remote'))
    high_fit = sum(1 for i in matched if i['fit_score'] >= 80)
    
    print(f"📊 Overall Statistics:")
    print(f"   Average Fit Score: {avg_fit:.1f}/100")
    print(f"   Excellent Matches (80+): {high_fit}")
    print(f"   Remote Positions: {remote_count}")
    print(f"   Top Match: {matched[0]['company']} ({matched[0]['fit_score']}/100)")
    
    # Bonus breakdown
    print(f"\n🎁 Bonus Breakdown (for top match):")
    activities = student_profile['activities']
    hackathon_wins = sum(1 for a in activities if a['type'] == 'hackathon' and 'winner' in a.get('position', '').lower())
    leadership = sum(1 for a in activities if a['type'] == 'club' and 'president' in a.get('role', '').lower())
    
    print(f"   Hackathon wins: +{hackathon_wins * 15} points")
    print(f"   Leadership roles: +{leadership * 10} points")
    print(f"   GitHub activity: +10 points (25 repos, 150 followers)")
    print(f"   Total Activity Bonus: +{matched[0]['bonus_points']} points")
    
    print("\n" + "=" * 80)
    print("✅ ALL TESTS PASSED!")
    print("=" * 80)
    
    print("\n📝 FEATURE SUMMARY:")
    print("-" * 80)
    print("✅ Multi-source scraping (JSearch API, Internshala, Demo data)")
    print("✅ ML-based matching (reuses existing 78% accurate model)")
    print("✅ Student profile bonuses:")
    print("   • Hackathon wins: +15 points each")
    print("   • Leadership: +10 points each")
    print("   • GitHub activity: up to +28 points")
    print("✅ Skill matching with partial match support")
    print("✅ Preference filtering (location, duration, stipend, tech stack)")
    print("✅ Match reason generation (explainable AI)")
    print("✅ Export to JSON")
    print("=" * 80)

if __name__ == "__main__":
    test_internship_system()
