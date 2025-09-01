"""
Test script to validate the Astronomy Sky Simulation API
"""
import requests
import json

def test_api():
    base_url = "http://localhost:5000"
    
    print("🌌 Testing Generative AI Astronomy Sky Simulation API")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"   Response: {response.json()}")
        else:
            print("❌ Health check failed")
    except Exception as e:
        print(f"❌ Health check error: {e}")
    
    # Test 2: Generate sky simulation
    print("\n2. Testing sky generation...")
    test_prompt = "Show me a clear winter night sky with visible constellations"
    
    try:
        response = requests.post(
            f"{base_url}/generate",
            json={"prompt": test_prompt},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Sky generation successful")
                print(f"   Prompt: {result.get('prompt')}")
                print(f"   Result length: {len(result.get('result', ''))} characters")
                print(f"   First 100 chars: {result.get('result', '')[:100]}...")
            else:
                print("❌ Sky generation failed")
                print(f"   Error: {result.get('error')}")
        else:
            print(f"❌ Sky generation failed with status: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Sky generation error: {e}")
    
    # Test 3: Test empty prompt
    print("\n3. Testing empty prompt validation...")
    try:
        response = requests.post(
            f"{base_url}/generate",
            json={"prompt": ""},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Empty prompt validation working")
        else:
            print("❌ Empty prompt validation not working")
    except Exception as e:
        print(f"❌ Empty prompt test error: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 API testing completed!")

if __name__ == "__main__":
    test_api()
