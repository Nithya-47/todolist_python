import sqlite3

# Database setup
DB_NAME = "todo.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    ''')
    conn.commit()
    conn.close()

# Add a new task
def add_task(task):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    conn.close()
    print(f"✅ Task added: '{task}'")

# View all tasks
def view_tasks():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()
    conn.close()

    if not tasks:
        print("📭 No tasks found.")
        return

    print("\n📝 To-Do List:")
    print("-" * 40)
    for task in tasks:
        status_symbol = "✅" if task[2] == "Done" else "❌"
        print(f"{task[0]}. {task[1]} [{status_symbol} {task[2]}]")
    print("-" * 40)

# Mark a task as done
def mark_done(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE tasks SET status = 'Done' WHERE id = ?", (task_id,))
    if c.rowcount == 0:
        print("⚠️ Task not found.")
    else:
        print(f"🎯 Task #{task_id} marked as done!")
    conn.commit()
    conn.close()

# Delete a task
def delete_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    if c.rowcount == 0:
        print("⚠️ Task not found.")
    else:
        print(f"🗑️ Task #{task_id} deleted.")
    conn.commit()
    conn.close()

# Main menu
def main():
    create_table()
    while True:
        print("\n========== To-Do List ==========")
        print("1️⃣  Add Task")
        print("2️⃣  View Tasks")
        print("3️⃣  Mark Task as Done")
        print("4️⃣  Delete Task")
        print("5️⃣  Exit")
        print("================================")

        choice = input("👉 Enter your choice (1-5): ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                add_task(task)
            else:
                print("⚠️ Task cannot be empty.")
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to mark as done: "))
                mark_done(task_id)
            except ValueError:
                print("⚠️ Invalid ID.")
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("⚠️ Invalid ID.")
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please enter 1–5.")

if __name__ == "__main__":
    main()
