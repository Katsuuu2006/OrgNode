# OrgNode Documentation

### 1. Problem & Fit

**Target User:** Student organization officers (e.g., Executive Board members, Committee Heads) and members managing inter-committee events and projects.

**The Core Pain Point:** When a student organization runs an event, tasks often stall between committees due to miscommunication or lack of visibility. Managing deliverables is chaotic because there is no unified system to prioritize urgent tasks or smoothly hand them off from one phase to the next (e.g., from Creatives designing a poster to Marketing publishing it).

**The Solution Fit:** OrgNode solves this by acting as an intelligent, automated workflow and task-triage manager. It provides a visual swimlane dashboard where tasks are automatically ranked by urgency using a priority queue (Max-Heap). When a task is marked "Completed" in one committee's swimlane, the system automatically drafts a standardized handoff ticket and assigns the dependent task to the next committee.

---

### 2. Technical Stack & Rationale

**Why HTML5, Tailwind CSS, Python (Flask), & SQLite?**

- **Zero Setup Barrier (Frontend):** By using Tailwind CSS via CDN and vanilla HTML, we bypass complex Node.js build steps or local server configurations for the frontend. The UI can be rapidly styled and tweaked on the fly.
- **Lightweight & Fast Backend:** Python with Flask provides a minimalistic and snappy backend framework. It perfectly handles form submissions, database queries, and routing without the bulky overhead of larger enterprise frameworks.
- **Persistent Local Database:** Employs SQLite as a mock persistent database (`orgnode.db`). This allows real-time task ingestion, status updates, and automated handoffs to sync smoothly without needing an external cloud database during a hackathon.
- **Efficient Data Structures:** Utilizes a custom Max-Heap (Priority Queue) in Python to dynamically sort active tasks by urgency, ensuring the most critical items always float to the top of the "Urgent Priority" swimlane.

**Responsive Optimization:**
- **Fluid Layouts:** Uses Tailwind's Flexbox and CSS Grid utilities. The dashboard scales automatically from a dual-column layout on wide desktop screens to a stacked single-column view on mobile phones.
- **Clean Interactions:** Standardizes button hover states, form inputs, and flash messages to provide a premium, intuitive user experience across all devices.

---

### 3. Meaningful AI Use Case & Innovation

**AI-Powered Generation & Smart Workflows:**
- **Rapid Hackathon Development:** The entire MVP, including the Max-Heap logic, Flask routing, and Tailwind styling, was architected and documented using Google Gemini.
- **Automated Handoffs (Value Add):** Traditional task boards rely on manual updates. OrgNode implements conditional trigger logic where the completion of a specific task (e.g., a "Poster" from Creatives) automatically generates a new contextual task for the next committee (Marketing).
- **Future Integration (Gemini Contextual Evaluation):** The system can be easily expanded to use Gemini's API to dynamically summarize task descriptions, generate detailed Standard Operating Procedures (SOPs) on the fly, or intelligently route ambiguous tasks to the correct committee based on their semantic context.

---

### 4. Technical MVP Architecture

**Structural Blueprint:**

- **`app.py` (The Central Hub):** The main Flask application that coordinates everything. It reads tasks from the SQLite database, pushes them through the triage Max-Heap to sort them by urgency, manages routing, and triggers the automated cross-committee handoff logic.
- **`triage.py` (The Engine):** Contains the `TaskTriageQueue` class. It implements a Max-Heap data structure using Python's `heapq` module to prioritize tasks mathematically based on their assigned urgency scores.
- **`init_db.py` (Database Setup):** A standalone script to initialize the SQLite database (`orgnode.db`). It creates the necessary tables and safely injects sample hackathon data for an immediate, populated demo experience.

**Aesthetics & Layout (`templates/`):**

- **`base.html`:** The master wrapper template. It integrates the Tailwind CSS CDN, features the Nano Banana and Gemini branding in a sleek navigation bar, and handles the dynamic flash messaging system for automated alerts.
- **`dashboard.html`:** The core user interface extending `base.html`. It features a two-column layout: an ingestion form on the left for adding new tasks, and dynamic visual swimlanes on the right ("Urgent Priority" and "Standard Pipeline") that dynamically render the prioritized tasks from the backend.
