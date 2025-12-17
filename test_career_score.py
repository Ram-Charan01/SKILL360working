"""
Test Holistic Career Score Calculator
Demonstrates comprehensive scoring across all 7 components
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from career_score_calculator import get_career_score_calculator

def test_career_score():
    """Test complete career scoring system"""
    
    print("=" * 80)
    print("🎯 HOLISTIC CAREER SCORE CALCULATOR TEST")
    print("=" * 80)
    
    calculator = get_career_score_calculator()
    
    # Comprehensive student profile
    print("\n[Creating Test Profile]")
    print("-" * 80)
    
    profile_data = {
        # 1. Resume Data
        'resume_data': {
            'ats_score': 85,
            'skills': ['Python', 'React', 'TensorFlow', 'AWS', 'Docker', 'Kubernetes',
                      'Node.js', 'MongoDB', 'PostgreSQL', 'Git', 'CI/CD', 'Machine Learning',
                      'Deep Learning', 'NLP', 'Computer Vision', 'Django', 'Flask', 'REST APIs'],
            'text': """
            Software Engineer with 2 years of experience building scalable web applications.
            Proficient in Python, React, and cloud technologies. Led development of ML-powered
            recommendation system serving 100K+ users. Strong foundation in data structures,
            algorithms, and system design. Passionate about AI/ML and open source.
            Education: B.Tech in Computer Science (GPA: 8.5/10)
            """
        },
        
        # 2. GitHub Data
        'github_data': {
            'profile': {
                'public_repos': 28,
                'followers': 180
            },
            'top_repos': [
                {'name': 'ml-recommender', 'stars': 65, 'forks': 12, 'language': 'Python'},
                {'name': 'react-dashboard', 'stars': 42, 'forks': 8, 'language': 'JavaScript'},
                {'name': 'cloud-deploy-tool', 'stars': 28, 'forks': 5, 'language': 'Go'},
                {'name': 'ai-chatbot', 'stars': 35, 'forks': 7, 'language': 'Python'},
                {'name': 'devops-scripts', 'stars': 18, 'forks': 3, 'language': 'Shell'}
            ]
        },
        
        # 3. Portfolio Analysis
        'portfolio_analysis': {
            'portfolio_strength': 88,
            'diversity_score': 85,
            'complexity_distribution': {
                'Advanced': 3,
                'Intermediate': 5,
                'Beginner': 2
            }
        },
        
        # 4. Certificates
        'certificates': [
            {
                'name': 'AWS Certified Solutions Architect',
                'platform': 'AWS',
                'credibility_score': 100
            },
            {
                'name': 'Google Cloud Professional',
                'platform': 'Google Cloud',
                'credibility_score': 100
            },
            {
                'name': 'Machine Learning Specialization',
                'platform': 'Coursera',
                'credibility_score': 90
            },
            {
                'name': 'Full Stack Web Development',
                'platform': 'Udemy',
                'credibility_score': 70
            }
        ],
        
        # 5. Activities
        'activities': [
            {
                'type': 'hackathon',
                'name': 'HackMIT 2024',
                'position': 'Winner (1st Place)',
                'tech_stack': 'Python, TensorFlow, React',
                'skills': ['Python', 'TensorFlow', 'React'],
                'date': '2024-09-15'
            },
            {
                'type': 'hackathon',
                'name': 'ETHGlobal',
                'position': 'Finalist',
                'tech_stack': 'Solidity, Web3, React',
                'skills': ['Solidity', 'Web3', 'React'],
                'date': '2024-08-20'
            },
            {
                'type': 'club',
                'organization': 'Google Developer Student Club',
                'role': 'President',
                'skills': ['Leadership', 'Communication'],
                'added_date': '2024-01-01'
            },
            {
                'type': 'speaking',
                'event_name': 'PyConf India 2024',
                'topic': 'ML in Production',
                'skills': ['Python', 'Machine Learning'],
                'date': '2024-10-15'
            },
            {
                'type': 'volunteer',
                'cause': 'Teaching coding to underprivileged',
                'hours': 85,
                'skills': ['Teaching', 'Python'],
                'added_date': '2024-06-01'
            }
        ],
        
        # 6. Activity Summary
        'activity_summary': {
            'metrics': {
                'impact_score': 92,
                'diversity_score': 100,
                'total_activities': 5
            },
            'achievements': {
                'hackathon_wins': 1,
                'leadership_roles': 1,
                'conference_talks': 1,
                'total_volunteer_hours': 85
            }
        },
        
        # 7. Interview Data
        'interview_data': {
            'evaluations': [
                {'overall_score': 88},
                {'overall_score': 92},
                {'overall_score': 85},
                {'overall_score': 90},
                {'overall_score': 87}
            ],
            'readiness_score': 89
        },
        
        # 8. Progress Data
        'progress_data': {
            'total_sessions': 25,
            'achievements_count': 18,
            'streak_days': 42,
            'skills_assessed': 30
        }
    }
    
    print("✅ Profile Created:")
    print(f"   Resume: {profile_data['resume_data']['ats_score']}/100 ATS, {len(profile_data['resume_data']['skills'])} skills")
    print(f"   GitHub: {profile_data['github_data']['profile']['public_repos']} repos, {profile_data['github_data']['profile']['followers']} followers")
    print(f"   Certificates: {len(profile_data['certificates'])} certifications")
    print(f"   Activities: {len(profile_data['activities'])} (1 win, 1 leadership, 1 talk)")
    print(f"   Interviews: {len(profile_data['interview_data']['evaluations'])} practice sessions")
    
    # Calculate score
    print("\n\n[Calculating Holistic Career Score]")
    print("-" * 80)
    
    result = calculator.calculate_career_score(profile_data)
    
    # Display results
    print(f"\n🎯 TOTAL CAREER SCORE: {result['total_score']}/{result['max_score']}")
    print(f"   {result['label']}")
    print(f"   {result['description']}")
    print(f"   Percentile: Top {100-result['percentile']}% (Better than {result['percentile']}% of candidates)")
    print(f"   Trend: {result['trend']}")
    
    # Component breakdown
    print("\n\n📊 COMPONENT BREAKDOWN:")
    print("-" * 80)
    
    components = result['components']
    
    for idx, (component_key, component_data) in enumerate(components.items(), 1):
        component_name = component_key.replace('_', ' ').title()
        score = component_data['score']
        max_score = component_data['max']
        percentage = component_data['percentage']
        
        # Emoji based on performance
        if percentage >= 80:
            emoji = "✅"
        elif percentage >= 60:
            emoji = "🟡"
        else:
            emoji = "🔴"
        
        print(f"\n{idx}. {emoji} {component_name}")
        print(f"   Score: {score}/{max_score} ({percentage}%)")
        print(f"   {'█' * int(percentage/5)}")
    
    # Recommendations
    print("\n\n💡 PERSONALIZED RECOMMENDATIONS:")
    print("-" * 80)
    
    for idx, rec in enumerate(result['recommendations'], 1):
        print(f"\n{idx}. {rec['title']}")
        print(f"   Impact: {rec['impact']}")
        print(f"   Difficulty: {rec['difficulty']}")
        print(f"   Actions:")
        for action in rec['actions']:
            print(f"      - {action}")
    
    # Next milestone
    print("\n\n🎯 NEXT MILESTONE:")
    print("-" * 80)
    
    milestone = result['next_milestone']
    print(f"   Target: {milestone['milestone']} points ({milestone['label']})")
    print(f"   Points Needed: {milestone['points_needed']}")
    print(f"   Estimated Time: {milestone.get('estimated_time', 'N/A')}")
    
    # Score history
    if result['history']:
        print("\n\n📈 SCORE HISTORY:")
        print("-" * 80)
        
        for entry in result['history'][-5:]:
            date = entry['date'][:10]
            score = entry['score']
            print(f"   {date}: {score} points")
    
    # Comparative analysis
    print("\n\n🎯 COMPARATIVE ANALYSIS:")
    print("-" * 80)
    
    score = result['total_score']
    
    if score >= 900:
        comparison = "Elite level - comparable to industry leaders"
    elif score >= 800:
        comparison = "Exceptional - comparable to senior engineers at top companies"
    elif score >= 700:
        comparison = "Strong - comparable to mid-level engineers with 3-5 years experience"
    elif score >= 600:
        comparison = "Good - comparable to junior engineers with 1-2 years experience"
    else:
        comparison = "Developing - comparable to early-career professionals"
    
    print(f"   Your profile is: {comparison}")
    
    # Summary
    print("\n\n" + "=" * 80)
    print("✅ CAREER SCORE CALCULATION COMPLETE!")
    print("=" * 80)
    
    print("\n📝 SYSTEM SUMMARY:")
    print("-" * 80)
    print("✅ 7 components evaluated:")
    print("   1. Resume Quality (15% weight)")
    print("   2. Skills Portfolio (20% weight)")
    print("   3. Project Portfolio (15% weight)")
    print("   4. Certifications (10% weight)")
    print("   5. Activities & Achievements (20% weight)")
    print("   6. Interview Readiness (10% weight)")
    print("   7. Career Trajectory (10% weight)")
    print("\n✅ Holistic approach considers:")
    print("   • Technical skills + proof")
    print("   • Real projects + impact")
    print("   • Hackathons + leadership")
    print("   • Certifications + credibility")
    print("   • Interview preparation")
    print("   • Career growth trajectory")
    print("\n✅ Unlike ATS score (resume-only):")
    print("   • Comprehensive profile assessment")
    print("   • Weighted scoring algorithm")
    print("   • Actionable recommendations")
    print("   • Comparative percentile ranking")
    print("   • Score history tracking")
    print("=" * 80)

if __name__ == "__main__":
    test_career_score()
