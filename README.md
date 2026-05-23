# 🍌 OrgNode (by Nano Banana)

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Backend-green.svg)
![Tailwind](https://img.shields.io/badge/Tailwind_CSS-Frontend-38B2AC.svg)
![Powered by Gemini](https://img.shields.io/badge/Powered_by-Gemini-8A2BE2.svg)

**OrgNode** is an automated workflow and task-triage manager designed specifically for university student organizations. 

When a student org runs an event, tasks often stall between committees due to miscommunication or lack of visibility. OrgNode solves this by acting as an intelligent intermediary—using priority data structures to rank urgent tasks and automatically handing off deliverables between committees (e.g., from Creatives to Marketing) the moment they are ready.

---

## ✨ Core Features

- **🔥 Priority-Based Triage:** Utilizes a priority queue (Max-Heap) backend to automatically push the most critical and time-sensitive tasks to the top of an officer's dashboard.
- **🔄 Automated Cross-Committee Handoffs:** When a task is marked "Completed" in one committee's swimlane, the system automatically drafts a standardized handoff ticket and assigns the dependent task to the next committee.
- **📊 Visual Swimlane Dashboard:** A clean, intuitive interface for tracking task statuses across different phases of a project.
- **🤖 AI-Powered Generation:** Built and documented using Google Gemini for rapid hackathon development.

---

## 🛠️ Tech Stack

- **Frontend:** HTML5, Tailwind CSS (via Jinja2 templates)
- **Backend:** Python, Flask
- **Database:** SQLite
- **Data Structures:** Priority Queues / Max-Heaps (for task sorting)

---

## 🚀 Getting Started

Follow these instructions to set up and run OrgNode on your local machine for development and demonstration.

### Prerequisites

- Python 3.8 or higher installed on your machine.
- `pip` (Python package installer).

### Installation

1. **Clone the repository:**
```bash
   git clone [https://github.com/your-username/OrgNode.git](https://github.com/your-username/OrgNode.git)
   cd OrgNode
