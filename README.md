# TaskFlow – Smart Task & Project Management Platform

<p align="center">
  <b>A Trello-inspired project management application built with Django</b>
</p>

<p align="center">
  <a href="https://harsh959944.pythonanywhere.com">Live Demo</a> •
  <a href="https://github.com/Harshgithub321/TaskFlow">GitHub Repository</a>
</p>

---

## 1. Project Overview

**TaskFlow** is a web-based task and project management application designed to help individuals and teams organize their work, manage tasks, collaborate efficiently, and track project progress from a centralized dashboard.

The application follows a board-based workflow inspired by popular project management platforms such as Trello. Users can create multiple project boards, organize work into lists, add task cards, and move tasks between different stages using drag-and-drop functionality.

TaskFlow also implements **Role-Based Access Control (RBAC)**, allowing board owners to collaborate with members and viewers while maintaining different permission levels.

Additionally, the application provides a Board Summary feature that generates useful task statistics, helping users understand the current status and progress of their projects.

**Live Application:** https://harsh959944.pythonanywhere.com

## 2. Problem Statement

Managing projects through spreadsheets, messages, or scattered notes can make it difficult to track responsibilities, monitor progress, and coordinate team activities.

Some common challenges include:

- Difficulty organizing multiple projects and tasks.
- Lack of visibility into pending and completed work.
- Inefficient task status updates.
- Difficulty managing team access and permissions.
- No centralized view of project progress.

TaskFlow addresses these challenges by providing a centralized platform where users can create boards, organize tasks, collaborate through role-based permissions, and monitor project progress.

## 3. Key Features

### 3.1 User Authentication

TaskFlow provides a secure authentication workflow using Django's built-in authentication system.

Features include:
- User registration and account creation.
- Login and logout functionality.
- Authentication-protected application pages.
- User-specific dashboard access.

### 3.2 Dashboard Management

The dashboard acts as the central workspace for users.

Users can:
- View their available project boards.
- Create new project boards.
- Open and manage existing boards.
- Organize different projects independently.

### 3.3 Board Management

Each board represents an individual project or workspace.

Users can create boards for different purposes, such as:
- Software Development
- Academic Projects
- Team Assignments
- Personal Task Management

Each board contains multiple task lists and cards to organize the workflow.

### 3.4 List Management

Lists help organize tasks according to their current stage.

For example:

| List | Purpose |
|---|---|
| To Do | Tasks that are not started |
| In Progress | Tasks currently being worked on |
| Done | Completed tasks |

Users can create and delete lists according to their project requirements.

### 3.5 Task Card Management

Cards represent individual tasks inside a board.

Users can:
- Create new task cards.
- Edit existing task details.
- Delete unnecessary cards.
- Organize tasks under different lists.
- Assign priority information to tasks.

This makes it easier to break larger projects into manageable activities.

### 3.6 Drag-and-Drop Functionality

TaskFlow supports drag-and-drop task movement between lists.

Instead of manually editing task status, users can drag a card from one list and drop it into another.

**How it works:**

1. A user selects a task card.
2. The user drags it to another list.
3. JavaScript handles the drag-and-drop interaction.
4. An AJAX request sends the updated task information to the Django backend.
5. The backend processes the request and updates the database.
6. The updated task position is reflected in the application.

This provides a smoother and more interactive task management experience.

### 3.7 Role-Based Access Control (RBAC)

One of the important features of TaskFlow is its role-based permission system.

Board owners can share their boards with other users by assigning different roles.

| Role | Permissions |
|---|---|
| Owner | Full control over the board and its management |
| Member | Can add, edit and move tasks |
| Viewer | Can view board information without modifying tasks |

**Owner**
- Has complete control over the board.
- Can manage board members and their roles.
- Can manage project tasks and lists.

**Member**
- Can collaborate on the board.
- Can create and edit tasks.
- Can move tasks between lists.
- Cannot access owner-only management operations.

**Viewer**
- Can access and view board information.
- Cannot modify tasks or perform editing operations.

This permission structure helps maintain controlled collaboration between different users.

### 3.8 Board Summary

TaskFlow includes a Board Summary feature that provides a quick overview of project progress.

The summary calculates and displays:

- Total number of tasks.
- Number of completed tasks.
- Number of pending tasks.
- Number of high-priority tasks.
- Overall project completion percentage.

**Progress Calculation:**

Progress is calculated using the following formula:

`Progress = (Completed Tasks / Total Tasks) × 100`

For example, if a board contains 20 tasks and 10 are completed, the project progress is 50%.

The summary uses rule-based calculations from existing board data to provide useful project insights.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Web framework and application logic |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive interface |
| JavaScript | Interactive frontend functionality |
| AJAX | Asynchronous communication with the backend |
| Git | Version control |
| GitHub | Source code hosting |
| PythonAnywhere | Application deployment |

## 5. System Architecture

TaskFlow follows a Django-based Model-View-Template (MVT) architecture.

**Application Workflow:**

1. The user interacts with the frontend through a web browser.
2. HTTP requests are sent to Django URL routes.
3. Django views process the incoming requests.
4. Models interact with the SQLite database.
5. The backend returns the appropriate response or rendered template.
6. JavaScript and AJAX support interactive operations such as moving task cards.

**Architecture Components:**

- **Model:** Manages application data and database operations.
- **View:** Handles application logic, authentication, permissions and requests.
- **Template:** Displays the user interface using HTML and Django Template Language.
- **JavaScript:** Handles frontend interactions and drag-and-drop functionality.
- **Database:** Stores user, board, list, card and membership information.

## 6. Database Design

TaskFlow uses SQLite as its relational database.

The main application models include:

### Board
Represents an individual project workspace.

Stores information related to project boards and their ownership.

### TaskList
Represents a list inside a board.

Used to organize tasks into different workflow stages.

### Card
Represents an individual task.

Stores task-related information, including its position and priority.

### BoardMembership
Manages user participation and role assignments for boards.

Helps implement the Owner, Member and Viewer permission system.

**Conceptual Relationship:**

- A board can contain multiple task lists.
- A task list can contain multiple cards.
- A board can have multiple user memberships.
- Membership roles determine the actions users can perform.

## 7. Project Directory Structure

```text
TaskFlow/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── workspace/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   └── workspace/
│       ├── dashboard.html
│       └── board_detail.html
│
├── static/
│
├── manage.py
├── requirements.txt
└── README.md
```

*Note: This structure highlights the main application files. Additional files and templates may exist in the repository.*

## 8. Installation and Local Setup

Follow these steps to run TaskFlow on your local machine.

### Prerequisites

- Python 3.10 or a compatible supported version.
- Git.
- Basic knowledge of command-line operations.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Harshgithub321/TaskFlow.git
```

```bash
cd TaskFlow
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Open the Application

Visit:

`http://127.0.0.1:8000/`

The TaskFlow application should now be available locally.

## 9. Deployment

TaskFlow is deployed using **PythonAnywhere**.

Deployment URL:

https://harsh959944.pythonanywhere.com

The deployment process includes:

1. Hosting the source code on GitHub.
2. Cloning the repository on PythonAnywhere.
3. Creating and activating a Python virtual environment.
4. Installing project dependencies.
5. Configuring the Django WSGI application.
6. Applying database migrations.
7. Collecting static files.
8. Configuring static file mapping.
9. Reloading the hosted web application.

The deployed application can be accessed through the public live URL.

## 10. Security and Access Management

The application uses Django's built-in authentication capabilities and server-side permission checks.

Important security considerations include:

- Authentication is required for protected application pages.
- Board access is controlled through ownership and membership.
- Role permissions are checked before performing restricted actions.
- Django's CSRF protection is used for applicable requests.
- Deployment configuration uses a separate secret key and production debug settings.

## 11. Learning Outcomes

Developing TaskFlow provided practical experience in:

- Building web applications using Python and Django.
- Understanding Django's MVT architecture.
- Designing relational database models.
- Implementing CRUD operations.
- Working with user authentication and authorization.
- Implementing role-based access control.
- Connecting JavaScript frontend interactions with Django backend views.
- Using AJAX for asynchronous requests.
- Implementing drag-and-drop functionality.
- Managing application dependencies and virtual environments.
- Using Git and GitHub for version control.
- Deploying a Django application on a cloud hosting platform.

## 12. Future Enhancements

Some improvements that can be added in future versions include:

- Real-time collaboration between team members.
- Email and in-app notifications.
- Task deadlines and reminders.
- File attachments for task cards.
- Advanced project analytics and reports.
- Activity history and audit logs.
- Integration with third-party productivity tools.
- AI-powered task recommendations and natural-language project summaries.

## 13. Author

**Harsh Srivastava**

B.Tech – Computer Science and Engineering  
Amity University, Noida

**GitHub:** [Harshgithub321](https://github.com/Harshgithub321)

---

## 14. Project Links

| Resource | Link |
|---|---|
| Live Application | https://harsh959944.pythonanywhere.com |
| GitHub Repository | https://github.com/Harshgithub321/TaskFlow |

---

<p align="center">
  <b>TaskFlow – Organize Work. Manage Tasks. Track Progress.</b>
</p>
