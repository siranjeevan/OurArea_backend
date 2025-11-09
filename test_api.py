import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"

def test_auth():
    print("=== Testing Authentication ===")
    
    # Test signup
    signup_data = {
        "email": "test@example.com",
        "username": "testuser",
        "name": "Test User",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
    print(f"Signup: {response.status_code}")
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"Token received: {token[:20]}...")
        return token
    else:
        print(f"Signup failed: {response.text}")
        
        # Try login if user exists
        login_data = {"username": "testuser", "password": "testpass123"}
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        if response.status_code == 200:
            token = response.json()["access_token"]
            print(f"Login successful: {token[:20]}...")
            return token
    return None

def test_user_profile(token):
    print("\n=== Testing User Profile ===")
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get profile
    response = requests.get(f"{BASE_URL}/users/me", headers=headers)
    print(f"Get profile: {response.status_code}")
    
    # Update profile
    update_data = {
        "name": "Updated Test User",
        "bio": "This is a test bio"
    }
    response = requests.put(f"{BASE_URL}/users/me", json=update_data, headers=headers)
    print(f"Update profile: {response.status_code}")
    
    # Add location
    location_data = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "address": "Bangalore, India"
    }
    response = requests.post(f"{BASE_URL}/users/me/location", json=location_data, headers=headers)
    print(f"Add location: {response.status_code}")

def test_areas():
    print("\n=== Testing Areas ===")
    
    # Get nearby areas
    params = {"lat": 12.9716, "lng": 77.5946}
    response = requests.get(f"{BASE_URL}/areas/near", params=params)
    print(f"Get nearby areas: {response.status_code}")
    return response.json() if response.status_code == 200 else []

def test_posts(token, area_id=1):
    print("\n=== Testing Posts ===")
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create post
    post_data = {
        "title": "Test Event Post",
        "content": "This is a test event in our area. Join us!",
        "area_id": area_id,
        "event_date": (datetime.now() + timedelta(days=7)).isoformat(),
        "max_participants": 10
    }
    response = requests.post(f"{BASE_URL}/posts/", json=post_data, headers=headers)
    print(f"Create post: {response.status_code}")
    
    if response.status_code == 200:
        post_id = response.json()["id"]
        
        # Get post
        response = requests.get(f"{BASE_URL}/posts/{post_id}")
        print(f"Get post: {response.status_code}")
        
        # Like post
        response = requests.post(f"{BASE_URL}/posts/{post_id}/like", headers=headers)
        print(f"Like post: {response.status_code}")
        
        # Wishlist post
        response = requests.post(f"{BASE_URL}/posts/{post_id}/wishlist", headers=headers)
        print(f"Wishlist post: {response.status_code}")
        
        # Join event
        response = requests.post(f"{BASE_URL}/posts/{post_id}/join", headers=headers)
        print(f"Join event: {response.status_code}")
        
        # Add comment
        comment_data = {"content": "Great event! Looking forward to it."}
        response = requests.post(f"{BASE_URL}/posts/{post_id}/comments", json=comment_data, headers=headers)
        print(f"Add comment: {response.status_code}")
        
        # Get comments
        response = requests.get(f"{BASE_URL}/posts/{post_id}/comments")
        print(f"Get comments: {response.status_code}")
        
        return post_id
    return None

def test_feed(area_id=1):
    print("\n=== Testing Feed ===")
    
    params = {"area_id": area_id, "skip": 0, "limit": 10}
    response = requests.get(f"{BASE_URL}/posts/", params=params)
    print(f"Get feed: {response.status_code}")
    if response.status_code == 200:
        posts = response.json()
        print(f"Found {len(posts)} posts in feed")

def test_search():
    print("\n=== Testing Search ===")
    
    params = {"q": "test", "skip": 0, "limit": 10}
    response = requests.get(f"{BASE_URL}/search/", params=params)
    print(f"Search posts: {response.status_code}")

def test_reports(token, post_id):
    print("\n=== Testing Reports ===")
    headers = {"Authorization": f"Bearer {token}"}
    
    if post_id:
        report_data = {
            "post_id": post_id,
            "reason": "spam",
            "description": "This post looks like spam content"
        }
        response = requests.post(f"{BASE_URL}/reports/", json=report_data, headers=headers)
        print(f"Report post: {response.status_code}")

def main():
    print("Starting API Tests...")
    
    # Test authentication
    token = test_auth()
    if not token:
        print("Authentication failed. Cannot continue tests.")
        return
    
    # Test user profile
    test_user_profile(token)
    
    # Test areas
    areas = test_areas()
    area_id = areas[0]["id"] if areas else 1
    
    # Test posts
    post_id = test_posts(token, area_id)
    
    # Test feed
    test_feed(area_id)
    
    # Test search
    test_search()
    
    # Test reports
    if post_id:
        test_reports(token, post_id)
    
    print("\n=== All tests completed ===")

if __name__ == "__main__":
    main()