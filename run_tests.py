import subprocess
import time
import sys
import os

def run_server():
    """Start the FastAPI server"""
    print("Starting FastAPI server...")
    return subprocess.Popen([
        sys.executable, "-m", "uvicorn", "main:app", "--reload", "--port", "8000"
    ], cwd=os.getcwd())

def seed_database():
    """Seed the database with sample data"""
    print("Seeding database...")
    subprocess.run([sys.executable, "seed_data.py"])

def run_api_tests():
    """Run API tests"""
    print("Running API tests...")
    subprocess.run([sys.executable, "test_api.py"])

def main():
    # Seed database first
    seed_database()
    
    # Start server
    server_process = run_server()
    
    try:
        # Wait for server to start
        print("Waiting for server to start...")
        time.sleep(5)
        
        # Run tests
        run_api_tests()
        
    except KeyboardInterrupt:
        print("Stopping server...")
    finally:
        server_process.terminate()
        server_process.wait()

if __name__ == "__main__":
    main()