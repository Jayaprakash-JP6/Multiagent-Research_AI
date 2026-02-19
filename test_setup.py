import os
import sys
from dotenv import load_dotenv

def print_header(text):
    """Print a nice header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def check_python_version():
    """Check Python version"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} (Good!)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False

def check_packages():
    """Check if required packages are installed"""
    print("\n📦 Checking required packages...")
    required = ['crewai', 'crewai_tools', 'dotenv', 'streamlit']
    all_installed = True
    
    for package in required:
        try:
            if package == 'dotenv':
                __import__('dotenv')
                module_name = 'python-dotenv'
            elif package == 'crewai_tools':
                __import__('crewai_tools')
                module_name = 'crewai-tools'
            else:
                __import__(package)
                module_name = package
            print(f"   ✅ {module_name}")
        except ImportError:
            print(f"   ❌ {module_name} - NOT INSTALLED")
            all_installed = False
    
    if not all_installed:
        print("\n💡 Install missing packages with:")
        print("   pip install -r requirements.txt")
    
    return all_installed

def check_env_file():
    """Check if .env file exists and has required keys"""
    print("\n🔑 Checking .env file...")
    
    if not os.path.exists('.env'):
        print("   ❌ .env file NOT FOUND")
        print("\n💡 Create a .env file with:")
        print("   NVIDIA_NIM_API_KEY=your-key-here")
        print("   SERPER_API_KEY=your-key-here")
        return False
    
    print("   ✅ .env file found")
    return True

def check_api_keys():
    """Check if API keys are set"""
    print("\n🔍 Checking API keys...")
    load_dotenv()
    
    nvidia_key = os.getenv('NVIDIA_NIM_API_KEY')
    serper_key = os.getenv('SERPER_API_KEY')
    
    all_keys_present = True
    
    if nvidia_key and len(nvidia_key) > 10:
        print(f"   ✅ NVIDIA_NIM_API_KEY set ({len(nvidia_key)} characters)")
    else:
        print("   ❌ NVIDIA_NIM_API_KEY missing or invalid")
        print("      Get one at: https://build.nvidia.com/")
        all_keys_present = False
    
    if serper_key and len(serper_key) > 10:
        print(f"   ✅ SERPER_API_KEY set ({len(serper_key)} characters)")
    else:
        print("   ❌ SERPER_API_KEY missing or invalid")
        print("      Get one at: https://serper.dev/api-key")
        all_keys_present = False
    
    return all_keys_present

def check_file_structure():
    """Check if required files and folders exist"""
    print("\n📁 Checking project structure...")
    
    required_files = [
        'crew.py',
        'main.py',
        'app.py',
        'agents/research_ai.py',
        'agents/analyst_ai.py',
        'agents/content_ai.py',
        'tasks/research_task.py',
        'tasks/analysis_task.py',
        'tasks/writing_task.py',
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - MISSING")
            all_present = False
    
    return all_present

def test_imports():
    """Test if we can import the crew"""
    print("\n🧪 Testing imports...")
    
    try:
        from crew import research_crew
        print("   ✅ Successfully imported research_crew")
        print(f"   ✅ Crew has {len(research_crew.agents)} agents")
        print(f"   ✅ Crew has {len(research_crew.tasks)} tasks")
        return True
    except Exception as e:
        print(f"   ❌ Failed to import: {str(e)}")
        return False

def main():
    """Run all checks"""
    print_header("🔬 CrewAI Research Assistant - Setup Test")
    
    print("This script will verify your installation is correct.\n")
    
    results = {
        'Python Version': check_python_version(),
        'Packages': check_packages(),
        'Env File': check_env_file(),
        'API Keys': check_api_keys(),
        'File Structure': check_file_structure(),
        'Imports': test_imports(),
    }
    
    # Summary
    print_header("📊 Summary")
    
    all_passed = True
    for check, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"   {status} - {check}")
        if not passed:
            all_passed = False
    
    print()
    
    if all_passed:
        print("🎉 " + "="*56 + " 🎉")
        print("   ALL CHECKS PASSED! You're ready to use the system!")
        print("🎉 " + "="*56 + " 🎉")
        print("\n💡 Next steps:")
        print("   1. Run: streamlit run app.py")
        print("   2. Or run: python main.py")
    else:
        print("⚠️  " + "="*55 + " ⚠️")
        print("   SOME CHECKS FAILED - Please fix the issues above")
        print("⚠️  " + "="*55 + " ⚠️")
        print("\n💡 Common fixes:")
        print("   - Install packages: pip install -r requirements.txt")
        print("   - Create .env file with your API keys")
        print("   - Make sure all files are in the correct folders")
    
    print()
    return 0 if all_passed else 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user.")
        sys.exit(1)