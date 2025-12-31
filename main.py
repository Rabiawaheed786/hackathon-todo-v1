import sys

# Phase 1: In-Memory Storage (Data temporary hai)
tasks: list[dict[str, str | bool]] = []

def main_menu():
    """Terminal par menu dikhane ke liye"""
    print("\n" + "═" * 45)
    print("      🌟 PANAVERSITY TODO - PHASE 1 🌟")
    print("═" * 45)
    print("  1. ➕ Add New Task")
    print("  2. 📋 View All Tasks")
    print("  3. 🗑️  Delete a Task")
    print("  4. 🚪 Exit Program")
    print("═" * 45)

def main():
    while True:
        main_menu()
        choice = input("\n👉 Select an option (1-4): ").strip()

        if choice == "1":
            title = input("\nTask ka naam likhein: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                print(f"✅ SUCCESS: '{title}' shamil ho gaya!")
            else:
                print("⚠️ ERROR: Task ka naam khali nahi ho sakta!")

        elif choice == "2":
            print("\n--- 📝 APKI TODO LIST ---")
            if not tasks:
                print("   ( List abhi khali hai )")
            else:
                for i, t in enumerate(tasks, 1):
                    # Status icon: Pending ke liye ⏳
                    print(f"  {i}. ⏳ {t['title']}")

        elif choice == "3":
            if not tasks:
                print("\n⚠️ Delete karne ke liye kuch nahi hai!")
            else:
                try:
                    num = int(input("\nDelete karne ke liye task number likhein: "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num-1)
                        print(f"🗑️ DELETED: '{removed['title']}'")
                    else:
                        print("❌ Invalid number! List mein se number chunein.")
                except ValueError:
                    print("⚠️ Sirf number enter karein (maslan: 1, 2).")

        elif choice == "4":
            print("\n👋 Phase 1 Kamyab raha. Allah Hafiz!")
            sys.exit()
        
        else:
            print("\n🚫 Galat option, dubara koshish karein.")

if __name__ == "__main__":
    main()