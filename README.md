# Switch → System
#### Video Demo:  <https://youtu.be/y0JG92mgzZw>
#### Description:

**Switch → System** is an interactive educational web application designed to demystify how computers "think" at the lowest level. It takes users on a journey from the fundamental unit of data—the binary switch (0/1)—through logic gates, and finally to building a working Half Adder that performs binary addition.

The project was built with a focus on **visual learning** and **interactive feedback**, ensuring that abstract concepts like XOR gates and binary carry bits are easy to understand through experimentation.

## Features

### 1. Interactive Learning
The core of the application is the **Learn** section, organized into three progressive stages:
- **Binary**: Users interact with a toggle switch to understand the ON (1) / OFF (0) states. A 4-bit binary counter allows users to toggle bits (8, 4, 2, 1) to see real-time decimal conversion.
- **Logic Gates**: An interactive playground for AND, OR, XOR, and NOT gates. Users control two input switches (A and B) and immediately see how each gate processes the signal.
- **Practice**: A sandbox environment to test combinations and verify understanding.

### 2. Half Adder Visualization
The application culminates in the **Half Adder** page. This section visually breaks down how a computer performs 1 + 1 using logic gates.
- **Visual Circuit**: Shows the flow of electricity from inputs A/B through the XOR (Sum) and AND (Carry) gates.
- **Real-time Math**: Displays the binary equation (e.g., `1 + 1 = 10`) alongside the decimal equivalent.

### 3. Knowledge Check (Quiz)
A built-in **Quiz** feature tests the user's understanding.
- **Randomized Questions**: A pool of questions ensures that every attempt offers a unique challenge.
- **Grading**: Instant feedback on score and time taken.
- **Persistent History**: Results are saved to a database to track improvement over time.

### 4. Progress Tracking
The **Progress** dashboard provides a personal overview of the user's journey.
- **Statistics**: Tracks total quizzes taken, average score, best score, and average completion time.
- **History Log**: A detailed table of past attempts.

---

## Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)

## Project Structure

The project is organized using the **Flask Blueprint** pattern to ensure scalability and code modularity.

```text
cs50 Final/
├── app/
│   ├── __init__.py          # Application Factory & DB Helper
│   ├── routes/              # Logic for each feature (Blueprints)
│   │   ├── home.py          # Landing page route
│   │   ├── learn.py         # Binary & Gates logic
│   │   ├── half_adder.py    # Half Adder route
│   │   ├── quiz.py          # Quiz logic & Grading
│   │   └── progress.py      # Stats calculation
│   ├── templates/           # Jinja2 HTML templates
│   │   ├── layout.html      # Base template (Navbar, Footer)
│   │   ├── home/            # Home page templates
│   │   ├── learn/           # Learn section templates
│   │   ├── half_adder/      # Half Adder templates
│   │   ├── quiz/            # Quiz templates
│   │   └── progress/        # Progress dashboard templates
│   └── static/              # Static assets
│       ├── css/style.css    # Global styles & specific component styles
│       ├── js/main.js       # Interactive classes (Switch, Gates)
│       └── images/          # Project assets
├── database/
│   └── schema.sql           # Database schema definition
├── init_db.py               # Utility script to initialize/reset DB
├── config.py                # Configuration settings
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── README.md                # Project Documentation
```

## Design Choices

### Blueprints
Instead of putting all routes in a single `app.py`, I used Flask Blueprints (`app/routes/`) to separate concerns. This makes the code much easier to read and maintain. For example, all quiz-related logic is isolated in `quiz.py`.

### Client-Side Interactivity
To ensure the application feels "alive", I used vanilla JavaScript (`main.js`) for the interactive elements. 
- A `Switch` class handles the visual toggling and state management of the UI switches.
- The Logic Gates and Half Adder are calculated in real-time on the client side to provide instant feedback without needing to reload the page or hit the server.

### Database Schema
I kept the schema simple but effective (`users` and `quiz_history`). While the app currently operates in "Single User Mode" (defaulting to User ID 1), the structure allows for future expansion to multi-user authentication without changing the table design.

## Installation & Usage

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd project_folder
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Initialize the Database**:
    ```bash
    python init_db.py
    ```

4.  **Run the Application**:
    ```bash
    python run.py
    ```

5.  **Open in Browser**:
    Visit `http://127.0.0.1:5000/`
