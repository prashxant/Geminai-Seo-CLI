import os
import sys
import argparse
from google import genai

def load_skill_prompt(command):
    """Load the markdown instructions from the appropriate SKILL.md file."""
    skill_dir = f"skills/seo-{command}"
    skill_file = os.path.join(skill_dir, "SKILL.md")
    
    if not os.path.exists(skill_file):
        print(f"Error: Command '{command}' not recognized.")
        print(f"Could not find skill file at {skill_file}")
        sys.exit(1)
        
    with open(skill_file, "r") as f:
        return f.read()

def run_seo_command(command, url):
    """Run the SEO analysis using Gemini."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set.")
        print("Please set it using: export GEMINI_API_KEY='your_api_key'")
        sys.exit(1)
        
    # Initialize the new genai client
    client = genai.Client(api_key=api_key)
    
    print(f"Loading '{command}' instructions...")
    skill_prompt = load_skill_prompt(command)
    
    print(f"Analyzing {url} with Gemini... (This may take a minute)")
    
    # Construct the full prompt
    full_prompt = (
        f"You are an expert SEO agent. Please follow the instructions in the attached "
        f"skill definition exactly to analyze the following URL: {url}\n\n"
        f"--- SKILL INSTRUCTIONS ---\n"
        f"{skill_prompt}\n"
        f"--------------------------\n\n"
        f"Please perform the analysis required by the skill for URL: {url}"
    )
    
    try:
        response = client.models.generate_content_stream(
            model='gemini-2.5-flash',
            contents=full_prompt,
        )
        print("\n--- GEMINI SEO ANALYSIS ---")
        for chunk in response:
            print(chunk.text, end="")
            sys.stdout.flush()
        print("\n---------------------------\n")
    except Exception as e:
        print(f"\nError connecting to Gemini API: {str(e)}")

def main():
    parser = argparse.ArgumentParser(description="Gemini SEO CLI - powered by claude-seo prompts")
    parser.add_argument("command", help="The SEO command to run (e.g., audit, page, technical, content)")
    parser.add_argument("url", help="The URL to analyze")
    
    args = parser.parse_args()
    run_seo_command(args.command, args.url)

if __name__ == "__main__":
    main()
