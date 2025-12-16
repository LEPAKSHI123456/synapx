"""
FNOL Agent - Setup & Test Script
Verifies dependencies and starts the web application
"""

import sys
import subprocess
import os

def install_dependencies():
    """Install required packages"""
    packages = ['Flask==2.3.2', 'Werkzeug==2.3.6']
    
    print("Installing dependencies...")
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✓ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")
            return False
    
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required = {
        'flask': 'Flask',
        'werkzeug': 'Werkzeug'
    }
    
    missing = []
    
    for module, name in required.items():
        try:
            __import__(module)
            print(f"✓ {name} is installed")
        except ImportError:
            print(f"✗ {name} is NOT installed")
            missing.append(name)
    
    return len(missing) == 0, missing

def main():
    print("=" * 60)
    print("FNOL Agent - Setup & Verification")
    print("=" * 60)
    print()
    
    # Check dependencies
    print("Checking dependencies...")
    all_good, missing = check_dependencies()
    print()
    
    if not all_good:
        print(f"Missing packages: {', '.join(missing)}")
        print()
        response = input("Would you like to install missing packages? (y/n): ")
        if response.lower() == 'y':
            if not install_dependencies():
                print("\nFailed to install dependencies")
                return False
            print()
            # Verify again
            all_good, _ = check_dependencies()
        else:
            print("Cannot proceed without dependencies")
            return False
    
    if all_good:
        print("\nAll dependencies are satisfied!")
        print("\n" + "=" * 60)
        print("Starting FNOL Agent Web Application...")
        print("=" * 60)
        print()
        print("The application will be available at: http://localhost:5000")
        print("Press Ctrl+C to stop the server")
        print()
        
        # Change to project directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Import and run app
        try:
            from app import app
            app.run(debug=True, host='0.0.0.0', port=5000)
        except ImportError as e:
            print(f"Error importing app: {e}")
            return False
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)
