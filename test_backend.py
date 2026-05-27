#!/usr/bin/env python3
"""
Simple test script to verify backend functionality
Run this after starting the FastAPI server
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_api():
    print("🧪 Testing Quiz Platform Backend API...")
    print("=" * 50)
    
    try:
        # Test 1: Root endpoint
        print("1. Testing root endpoint...")
        response = requests.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # Test 2: Get exams
        print("2. Testing exams endpoint...")
        response = requests.get(f"{BASE_URL}/exams")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            exams = response.json()
            print(f"   Found {len(exams)} exams")
            if exams:
                exam_id = exams[0]['id']
                print(f"   First exam: {exams[0]['name']}")
        print()
        
        # Test 3: Get subjects
        if 'exam_id' in locals():
            print("3. Testing subjects endpoint...")
            response = requests.get(f"{BASE_URL}/subjects/{exam_id}")
            print(f"   Status: {response.status_code}")
            if response.status_code == 200:
                subjects = response.json()
                print(f"   Found {len(subjects)} subjects")
                if subjects:
                    subject_id = subjects[0]['id']
                    print(f"   First subject: {subjects[0]['name']}")
            print()
            
            # Test 4: Get chapters
            if 'subject_id' in locals():
                print("4. Testing chapters endpoint...")
                response = requests.get(f"{BASE_URL}/chapters/{subject_id}")
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    chapters = response.json()
                    print(f"   Found {len(chapters)} chapters")
                    if chapters:
                        chapter_id = chapters[0]['id']
                        print(f"   First chapter: {chapters[0]['name']}")
                print()
                
                # Test 5: Start quiz
                if 'chapter_id' in locals():
                    print("5. Testing quiz start...")
                    quiz_data = {
                        "chapter_id": chapter_id,
                        "guest_id": "test_guest_123"
                    }
                    response = requests.post(f"{BASE_URL}/quiz/start", json=quiz_data)
                    print(f"   Status: {response.status_code}")
                    if response.status_code == 200:
                        quiz_session = response.json()
                        session_id = quiz_session['session_id']
                        print(f"   Session ID: {session_id}")
                    print()
                    
                    # Test 6: Get questions
                    if 'session_id' in locals():
                        print("6. Testing questions endpoint...")
                        response = requests.get(f"{BASE_URL}/quiz/{session_id}/questions")
                        print(f"   Status: {response.status_code}")
                        if response.status_code == 200:
                            questions = response.json()
                            print(f"   Found {len(questions)} questions")
                            if questions:
                                question_id = questions[0]['id']
                                print(f"   First question: {questions[0]['question'][:50]}...")
                        print()
                        
                        # Test 7: Submit answer
                        if 'question_id' in locals():
                            print("7. Testing answer submission...")
                            now = datetime.utcnow()
                            answer_data = {
                                "session_id": session_id,
                                "question_id": question_id,
                                "selected_option": 0,
                                "question_shown_at": now.isoformat(),
                                "answered_at": now.isoformat()
                            }
                            response = requests.post(f"{BASE_URL}/quiz/answer", json=answer_data)
                            print(f"   Status: {response.status_code}")
                            if response.status_code == 200:
                                result = response.json()
                                print(f"   Correct: {result['is_correct']}")
                                print(f"   Response time: {result['response_duration_sec']}s")
                            print()
                            
                            # Test 8: Complete quiz
                            print("8. Testing quiz completion...")
                            complete_data = {"session_id": session_id}
                            response = requests.post(f"{BASE_URL}/quiz/complete", json=complete_data)
                            print(f"   Status: {response.status_code}")
                            if response.status_code == 200:
                                result = response.json()
                                print(f"   Score: {result['score_percentage']}%")
                                print(f"   Correct: {result['correct_answers']}/{result['total_questions']}")
                            print()
                            
                            # Test 9: Get review
                            print("9. Testing review endpoint...")
                            response = requests.get(f"{BASE_URL}/quiz/{session_id}/review")
                            print(f"   Status: {response.status_code}")
                            if response.status_code == 200:
                                review = response.json()
                                print(f"   Questions: {len(review['questions'])}")
                                print(f"   Responses: {len(review['responses'])}")
                            print()
        
        # Test 10: Analytics
        print("10. Testing analytics endpoints...")
        analytics_endpoints = [
            "/analytics/dau",
            "/analytics/wau", 
            "/analytics/questions-metrics",
            "/analytics/avg-response-time",
            "/analytics/completion-rate",
            "/analytics/peak-hours",
            "/analytics/dropoff"
        ]
        
        for endpoint in analytics_endpoints:
            response = requests.get(f"{BASE_URL}{endpoint}")
            print(f"    {endpoint}: {response.status_code}")
        
        print()
        print("✅ Backend testing completed!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to backend server!")
        print("   Make sure the FastAPI server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Error during testing: {e}")

if __name__ == "__main__":
    test_api()