import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"
token = None
user_id = None

def print_test(test_name, passed, details=""):
    """Print test result with formatting"""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} | {test_name}")
    if details:
        print(f"    {details}")
    print()

def test_health_check():
    """Test 1: Health Check"""
    try:
        response = requests.get(f"{BASE_URL}/")
        passed = response.status_code == 200
        print_test("Health Check", passed, f"Status: {response.status_code}")
        return passed
    except Exception as e:
        print_test("Health Check", False, f"Error: {str(e)}")
        return False

def test_register():
    """Test 2: User Registration"""
    try:
        user_data = {
            "email": f"testuser{datetime.now().timestamp()}@test.com",
            "username": f"user{int(datetime.now().timestamp())}",
            "password": "Test123!",
            "full_name": "Test User",
            "age": 25,
            "gender": "male",
            "weight": 70,
            "height": 175,
            "fitness_goal": "weight_loss"
        }
        response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
        passed = response.status_code == 201
        print_test("User Registration", passed, 
                  f"Status: {response.status_code}, Email: {user_data['email']}")
        return passed, user_data
    except Exception as e:
        print_test("User Registration", False, f"Error: {str(e)}")
        return False, None

def test_login(email, password):
    """Test 3: User Login"""
    global token, user_id
    try:
        login_data = {
            "username": email,
            "password": password
        }
        response = requests.post(f"{BASE_URL}/api/auth/login", data=login_data)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            token = data.get("access_token")
            user_id = data.get("user", {}).get("id")
            print_test("User Login", passed, 
                      f"Token: {token[:30]}... | User ID: {user_id}")
        else:
            print_test("User Login", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("User Login", False, f"Error: {str(e)}")
        return False

def test_get_me():
    """Test 4: Get Current User"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            print_test("Get Current User", passed, 
                      f"Username: {data.get('username')}, Email: {data.get('email')}")
        else:
            print_test("Get Current User", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Get Current User", False, f"Error: {str(e)}")
        return False

def test_get_profile():
    """Test 5: Get User Profile"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/api/users/profile", headers=headers)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            print_test("Get User Profile", passed, 
                      f"BMI: {data.get('bmi', 'N/A')}, BMR: {data.get('bmr', 'N/A')}")
        else:
            print_test("Get User Profile", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Get User Profile", False, f"Error: {str(e)}")
        return False

def test_start_workout():
    """Test 6: Start Workout Session"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        workout_data = {
            "exercise_type": "pushups",
            "target_reps": 20
        }
        response = requests.post(f"{BASE_URL}/api/workouts/start", 
                                headers=headers, json=workout_data)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            session_id = data.get('session_id')
            print_test("Start Workout", passed, 
                      f"Session ID: {session_id}, Exercise: {workout_data['exercise_type']}")
            return passed, session_id
        else:
            print_test("Start Workout", passed, f"Status: {response.status_code}")
            return passed, None
    except Exception as e:
        print_test("Start Workout", False, f"Error: {str(e)}")
        return False, None

def test_complete_workout(session_id):
    """Test 7: Complete Workout Session"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        complete_data = {
            "duration": 300,
            "total_reps": 20,
            "calories_burned": 50,
            "average_form_score": 85.5
        }
        response = requests.post(f"{BASE_URL}/api/workouts/{session_id}/complete",
                                headers=headers, json=complete_data)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            print_test("Complete Workout", passed, 
                      f"Reps: {complete_data['total_reps']}, Calories: {complete_data['calories_burned']}")
        else:
            print_test("Complete Workout", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Complete Workout", False, f"Error: {str(e)}")
        return False

def test_workout_history():
    """Test 8: Get Workout History"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/api/workouts/history", headers=headers)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            count = len(data)
            print_test("Get Workout History", passed, f"Total workouts: {count}")
        else:
            print_test("Get Workout History", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Get Workout History", False, f"Error: {str(e)}")
        return False

def test_generate_diet_plan():
    """Test 9: Generate Diet Plan"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{BASE_URL}/api/diet/generate-plan", headers=headers)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            print_test("Generate Diet Plan", passed, 
                      f"Plan created with {len(data.get('meals', []))} meals")
        else:
            print_test("Generate Diet Plan", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Generate Diet Plan", False, f"Error: {str(e)}")
        return False

def test_chat():
    """Test 10: AI Chat"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        chat_data = {"message": "What exercises should I do for weight loss?"}
        response = requests.post(f"{BASE_URL}/api/chat/chat/message", 
                                headers=headers, json=chat_data)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            reply = data.get('reply', '')[:80]
            print_test("AI Chat", passed, f"Reply: {reply}...")
        else:
            print_test("AI Chat", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("AI Chat", False, f"Error: {str(e)}")
        return False

def test_analytics():
    """Test 11: Get Analytics"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/api/analytics/analytics/weekly", headers=headers)
        passed = response.status_code == 200
        
        if passed:
            data = response.json()
            print_test("Get Analytics", passed, 
                      f"Workouts: {data.get('total_workouts', 0)}, Streak: {data.get('current_streak', 0)}")
        else:
            print_test("Get Analytics", passed, f"Status: {response.status_code}")
        
        return passed
    except Exception as e:
        print_test("Get Analytics", False, f"Error: {str(e)}")
        return False

def run_all_tests():
    """Run all backend tests"""
    print("=" * 70)
    print("🧪 AI GYM ASSISTANT - BACKEND TESTING SUITE")
    print("=" * 70)
    print()
    
    results = []
    
    # Test 1: Health Check
    results.append(test_health_check())
    
    # Test 2-3: Register and Login
    passed, user_data = test_register()
    results.append(passed)
    
    if passed and user_data:
        passed = test_login(user_data["email"], user_data["password"])
        results.append(passed)
        
        if passed and token:
            # Tests 4-11: Protected endpoints
            results.append(test_get_me())
            results.append(test_get_profile())
            
            passed, session_id = test_start_workout()
            results.append(passed)
            
            if passed and session_id:
                results.append(test_complete_workout(session_id))
            
            results.append(test_workout_history())
            results.append(test_generate_diet_plan())
            results.append(test_chat())
            results.append(test_analytics())
    
    # Summary
    print("=" * 70)
    passed_count = sum(results)
    total_count = len(results)
    percentage = (passed_count / total_count * 100) if total_count > 0 else 0
    
    print(f"📊 TEST SUMMARY: {passed_count}/{total_count} tests passed ({percentage:.1f}%)")
    
    if percentage == 100:
        print("🎉 ALL TESTS PASSED! Your backend is ready for frontend integration!")
    elif percentage >= 80:
        print("⚠️  Most tests passed. Check failed tests above.")
    else:
        print("❌ Multiple tests failed. Review your backend implementation.")
    
    print("=" * 70)

if __name__ == "__main__":
    run_all_tests()