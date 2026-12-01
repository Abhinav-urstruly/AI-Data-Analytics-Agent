import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

print("\n" + "=" * 60)
print("🤖 AI DATA ANALYTICS AGENT")
print("=" * 60)

while True:

    print("\nChoose an option:")
    print("1. Ask Analytics Question")
    print("2. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":

        print("\nLaunching AI SQL Generator...\n")

        subprocess.run(
            ["python", str(BASE_DIR / "ai_sql_generator.py")],
            cwd=BASE_DIR.parent
        )

        print("\nGenerating Insights...\n")

        subprocess.run(
            ["python", str(BASE_DIR / "insight_generator.py")],
            cwd=BASE_DIR.parent
        )

    elif choice == "2":

        print("\n👋 Exiting Agent...")
        break

    else:

        print("\n❌ Invalid Choice")