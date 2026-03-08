from datetime import datetime

from dotenv import load_dotenv

load_dotenv()

from src.crew import build_crew


def run_crew():
    print("=" * 60)
    print("  AI CONTENT OPS CREW")
    print(f"  Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    crew = build_crew()
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("  CREW RUN COMPLETE")
    print(f"  Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    return result


if __name__ == "__main__":
    run_crew()
