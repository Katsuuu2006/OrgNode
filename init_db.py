import sqlite3

def init_database():
    conn = sqlite3.connect('orgnode.db')
    cursor = conn.cursor()

    # Create Tasks Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            committee TEXT NOT NULL,
            urgency INTEGER NOT NULL,
            deadline TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            description TEXT
        )
    ''')

    # Add sample data for the hackathon demo if table is empty
    cursor.execute("SELECT COUNT(*) FROM tasks")
    if cursor.fetchone()[0] == 0:
        sample_tasks = [
            ('Design Hackathon Event Poster', 'Creatives', 9, '2026-05-25', 'Pending', 'Create primary high-res key visual assets.'),
            ('Draft Sponsorship Package Deck', 'Finance', 8, '2026-05-26', 'Pending', 'Finalize packages for corporate partners.'),
            ('Publish Facebook Teaser Post', 'Marketing', 5, '2026-05-28', 'Pending', 'Wait for Creatives to hand off posters first.')
        ]
        cursor.executemany(
            'INSERT INTO tasks (title, committee, urgency, deadline, status, description) VALUES (?, ?, ?, ?, ?, ?)', 
            sample_tasks
        )
        conn.commit()
        print("Database initialized with sample student org tasks!")
    
    conn.close()

if __name__ == '__main__':
    init_database()
