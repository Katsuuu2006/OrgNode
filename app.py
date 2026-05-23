from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from triage import TaskTriageQueue

app = Flask(__name__)
app.secret_key = 'super-secret-hackathon-key'

def get_db_connection():
    conn = sqlite3.connect('orgnode.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    # 1. Triage Pipeline: Pass database rows into our Max-Heap Priority Queue
    triage_queue = TaskTriageQueue()
    for row in rows:
        # Only triage non-completed tasks onto the active priority list
        if row['status'] != 'Completed':
            triage_queue.push(
                task_id=row['id'],
                title=row['title'],
                committee=row['committee'],
                urgency=row['urgency'],
                deadline=row['deadline']
            )

    # 2. Re-assemble sorted tasks list from highest to lowest urgency
    prioritized_tasks = []
    while not triage_queue.is_empty():
        prioritized_tasks.append(triage_queue.pop())

    # 3. Categorize tasks into separate swimlanes for visual UI sorting
    swimlanes = {
        'Pending': [t for t in prioritized_tasks if t['urgency'] <= 5],
        'Urgent': [t for t in prioritized_tasks if t['urgency'] > 5],
        'Completed': [dict(r) for r in rows if r['status'] == 'Completed']
    }

    return render_template('dashboard.html', swimlanes=swimlanes)

@app.route('/add_task', methods=['POST'])
def add_task():
    title = request.form['title']
    committee = request.form['committee']
    urgency = int(request.form['urgency'])
    deadline = request.form['deadline']
    description = request.form['description']

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO tasks (title, committee, urgency, deadline, description) VALUES (?, ?, ?, ?, ?)',
        (title, committee, urgency, deadline, description)
    )
    conn.commit()
    conn.close()
    flash('Task added successfully into the triage stream!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/complete_task/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Fetch task details before updating to see if it triggers an automated handoff rule
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()

    if task:
        # Update current task to Completed
        cursor.execute("UPDATE tasks SET status = 'Completed' WHERE id = ?", (task_id,))
        
        # 🔄 Automated Cross-Committee Handoff Trigger Logic
        # Example: When Creatives finishes a poster asset, automatically assign the distribution to Marketing
        if task['committee'] == 'Creatives' and 'Poster' in task['title']:
            handoff_title = f"📢 DISTRIBUTE: {task['title']} Assets"
            handoff_desc = f"Automated Handoff from Creatives. Proceed with posting matching promotional assets on social media channels."
            
            cursor.execute(
                'INSERT INTO tasks (title, committee, urgency, deadline, description, status) VALUES (?, ?, ?, ?, ?, ?)',
                (handoff_title, 'Marketing', 8, task['deadline'], handoff_desc, 'Pending')
            )
            flash('Task complete! Auto-generated handoff ticket sent to Marketing.', 'info')
        else:
            flash('Task marked as completed.', 'success')
            
        conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
