import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("🏥 Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    return response.status_code == 200

def test_register():
    """Test user registration"""
    print("\n👤 Testing user registration...")
    data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "Test123!",
        "full_name": "Test User"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Token: {result.get('access_token', 'N/A')[:20]}...")
        return True, result.get('access_token')
    else:
        print(f"   Error: {response.text}")
        return False, None

def test_login():
    """Test user login"""
    print("\n🔐 Testing user login...")
    data = {
        "username": "demo@gym.com",
        "password": "demo123"
    }
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Token: {result.get('access_token', 'N/A')[:20]}...")
        return True, result.get('access_token')
    else:
        print(f"   Error: {response.text}")
        return False, None

def test_protected_route(token):
    """Test protected route with token"""
    print("\n🔒 Testing protected route...")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/api/users/profile", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        user = response.json()
        print(f"   User: {user.get('username')}")
        return True
    else:
        print(f"   Error: {response.text}")
        return False

def main():
    print("=" * 60)
    print("🧪 API Testing Suite")
    print("=" * 60)
    
    # Test 1: Health check
    if not test_health():
        print("\n❌ Health check failed! Is the server running?")
        return
    
    # Test 2: Login
    success, token = test_login()
    if not success:
        print("\n❌ Login failed! Run setup_complete.py first")
        return
    
    # Test 3: Protected route
    if not test_protected_route(token):
        print("\n❌ Protected route failed!")
        return
    
    print("\n" + "=" * 60)
    print("✅ All tests passed!")
    print("=" * 60)

if __name__ == "__main__":
    main()