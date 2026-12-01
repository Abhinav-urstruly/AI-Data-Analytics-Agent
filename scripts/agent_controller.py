import subprocess
import os

print("\n" + "="*60)
print("🤖 AI DATA ANALYTICS AGENT")
print("="*60)

while True:

    print("\nChoose an option:")

    print("1. Ask Analytics Question")

    print("2. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":

        print(
            "\nLaunching AI SQL Generator...\n"
        )

        os.system(
            "python scripts/ai_sql_generator.py"
        )

        print(
            "\nGenerating Insights...\n"
        )

        os.system(
            "python scripts/insight_generator.py"
        )

    elif choice == "2":

        print(
            "\n👋 Exiting Agent..."
        )

        break

    else:

        print(
            "\n❌ Invalid Choice"
        )