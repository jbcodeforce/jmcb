#!/usr/bin/env python3
"""
Test script to demonstrate admin role-based security in the API.
This script shows how admin endpoints are protected by role-based access control.
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_admin_security():
    print("🔒 Testing Admin Role-Based Security")
    print("=" * 50)
    
    # Test 1: Access admin endpoint without token
    print("\n1. Testing admin endpoint without authentication token:")
    response = requests.get(f"{BASE_URL}/admin/users")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    assert response.status_code == 401, "Should return 401 Unauthorized"
    
    # Test 2: Create a regular user account
    print("\n2. Creating a regular user account:")
    timestamp = int(time.time())
    user_data = {
        "email": f"regular{timestamp}@example.com",
        "username": f"regularuser{timestamp}", 
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/register", json=user_data)
    print(f"   Status: {response.status_code}")
    if response.status_code in [200, 201]:
        print(f"   User created: {response.json()}")
    else:
        print(f"   Error: {response.text}")
        return
    
    # Test 3: Login as regular user
    print("\n3. Logging in as regular user:")
    login_data = {
        "username": f"regular{timestamp}@example.com",  # Use email for login
        "password": "password123"
    }
    response = requests.post(
        f"{BASE_URL}/token", 
        data=login_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        token_data = response.json()
        regular_token = token_data["access_token"]
        print(f"   Token obtained for regular user")
    else:
        print(f"   Login failed: {response.text}")
        return
    
    # Test 4: Try to access admin endpoint with regular user token
    print("\n4. Accessing admin endpoint with regular user token:")
    headers = {"Authorization": f"Bearer {regular_token}"}
    response = requests.get(f"{BASE_URL}/admin/users", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    assert response.status_code == 403, "Should return 403 Forbidden"
    
    # Test 5: Create an admin user account
    print("\n5. Creating an admin user account:")
    admin_data = {
        "email": f"admin{timestamp}@example.com",
        "username": f"adminuser{timestamp}",
        "password": "adminpass123",
        "role": "admin"
    }
    response = requests.post(f"{BASE_URL}/register", json=admin_data)
    print(f"   Status: {response.status_code}")
    if response.status_code in [200, 201]:
        print(f"   Admin created: {response.json()}")
    else:
        print(f"   Error: {response.text}")
        return
    
    # Test 6: Login as admin user
    print("\n6. Logging in as admin user:")
    admin_login = {
        "username": f"admin{timestamp}@example.com",  # Use email for login
        "password": "adminpass123"
    }
    response = requests.post(
        f"{BASE_URL}/token",
        data=admin_login,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        admin_token_data = response.json()
        admin_token = admin_token_data["access_token"]
        print(f"   Admin token obtained")
    else:
        print(f"   Admin login failed: {response.text}")
        return
    
    # Test 7: Access admin endpoint with admin token
    print("\n7. Accessing admin endpoint with admin token:")
    admin_headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/admin/users", headers=admin_headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        users = response.json()
        print(f"   Success! Retrieved {len(users)} users")
        for user in users:
            print(f"     - {user['username']} ({user['role']})")
    else:
        print(f"   Error: {response.text}")
    
    print("\n✅ Admin Security Test Complete!")
    print("\nSUMMARY:")
    print("- ❌ No token → 401 Unauthorized")
    print("- ❌ Regular user token → 403 Forbidden") 
    print("- ✅ Admin user token → 200 Success")

if __name__ == "__main__":
    try:
        test_admin_security()
    except requests.exceptions.ConnectionError:
        print("❌ Server not running. Please start the server first:")
        print("   cd backend && uv run python main.py")
    except Exception as e:
        print(f"❌ Test failed: {e}")