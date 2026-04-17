========================================================
STRATOVIA NEXUS
AI-POWERED INVENTORY AND ANALYTICS PLATFORM
========================================================

Project Name:
Stratovia Nexus

Project Type:
Machine Learning based Web Application for Inventory & Performance Analytics

Developed Using:
Flask, Python, SQLite, HTML, CSS, JavaScript, 
Scikit-learn, XGBoost, Pandas, NumPy, Werkzeug

========================================================
1. PROJECT OVERVIEW
========================================================

Stratovia Nexus is a comprehensive, data-driven web platform designed for 
intelligent inventory management, sales velocity analytics, and machine learning-powered 
performance forecasting. The system provides multiple operational modules such as:

1. Inventory Management
2. Sales Velocity Analytics
3. Financial Cost Matrix
4. Dataset Upload and Model Training
5. Performance Analysis
6. Worker Task Management
7. Internal Messaging
8. System Audit Logs
9. Worker Profile Management
10. Admin Monitoring and Control

This project allows administrators to upload catalog datasets, train machine 
learning models, monitor inventory performance, assign tasks to workers, and 
gives workers a task-focused dashboard for inventory alerts and updates.

========================================================
2. MAIN OBJECTIVE
========================================================

The main objective of Stratovia Nexus is to support administrators and workers with 
intelligent decision-making by using machine learning techniques for inventory 
forecasting, sales tracking, and operational task management.

========================================================
3. FEATURES OF THE PROJECT
========================================================

- Worker Registration and Login
- Admin Login
- Role-Based Access Control
- Fast/Slow Moving Inventory Tracking
- Inventory Restock Alerts
- Financial Cost Matrix
- Sales Velocity Trend Graphs
- Dataset Upload via GUI
- Machine Learning Model Training (e.g., Random Forest)
- Performance Analytics Dashboard
- Task Assignment and Tracking
- Internal Messaging System
- Audit Logging for Admin Monitoring

========================================================
4. TECHNOLOGIES USED
========================================================

Frontend:
- HTML
- CSS
- JavaScript

Backend:
- Python
- Flask

Database:
- SQLite

Machine Learning & Data Processing:
- Scikit-learn
- XGBoost
- Pandas
- NumPy

========================================================
5. PROJECT FOLDER PURPOSE
========================================================

Important files/folders used in the project:

1. app.py
   Main application file containing routes, core logic, training endpoints, 
   login system, dashboards, and role management functionalities.

2. templates/
   Contains all HTML pages used in the project (e.g., index, dashboard, train, costs).

3. static/
   Contains CSS, JS, images, charts, and styling files.

4. uploads/
   Stores uploaded datasets (e.g., active_dataset.csv) serving as the platform's data source.

5. utils/
   Stores auxiliary scripts, including the ml_engine.py responsible for ML processing.

6. init_db.py
   Script to initialize the SQLite database schema for users, tasks, and logs.

7. users.db
   Stores the SQLite database used for login credentials, audit logs, messaging, and tasks.

========================================================
6. SOFTWARE REQUIREMENTS
========================================================

- Python 3.x
- Flask
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Werkzeug

========================================================
7. HOW TO RUN THE PROJECT
========================================================

Follow the below steps carefully to run Stratovia Nexus project:

STEP 1:
Open the project folder in your code editor or terminal.

STEP 2:
Make sure Python is installed on your system.

STEP 3:
Install all required libraries using the requirements.txt file:

pip install -r requirements.txt

STEP 4:
Go to the project folder where app.py is located.

STEP 5:
Initialize the database (first-time setup only):

python init_db.py

STEP 6:
Run the Flask application using:

python app.py

STEP 7:
After running, open your web browser and visit:

http://127.0.0.1:5000/

STEP 8:
The Stratovia Nexus home page will open.

========================================================
8. HOW TO USE THE PROJECT
========================================================

Stratovia Nexus can be used in the following step-by-step process based on roles.

--------------------------------------------------------
A. WORKER SIDE WORKING PROCESS
--------------------------------------------------------

STEP 1: Open the home page
- Launch the project in the browser.

STEP 2: Register as a worker
- Workers can register an account (requires an @gmail.com email).

STEP 3: Login as worker
- Provide email and password.

STEP 4: Open dashboard
- After successful login, the worker dashboard will be displayed.
- The dashboard highlights assigned tasks and critical inventory alerts.

STEP 5: View Inventory Alerts
- Check the fast-moving and low-selling items that require attention.

STEP 6: Manage Tasks
- Navigate to the tasks section to see what tasks the Admin assigned.
- Complete tasks and update their status.

STEP 7: Communication
- Send messages to admins regarding specific inventory changes.

STEP 8: Logout
- Worker safely logs out using the prominent interface button.

--------------------------------------------------------
B. ADMIN SIDE WORKING PROCESS
--------------------------------------------------------

STEP 1: Open login page
- Admin enters specific administrative credentials.

STEP 2: Login as admin
- Admin dashboard opens, granting deep access to the platform.

STEP 3: Manage Datasets
- Navigate to the upload page and upload an active_dataset.csv file.
- The platform dynamically parses Recieved_Stock and Remaining_Stock.

STEP 4: Initiate Model Training
- Go to the training portal.
- Manually trigger standard model training on the newly uploaded dataset.

STEP 5: View Performance & Costs
- Analyze the exact product costs within the Financial Cost Matrix.
- View ML accuracy metrics on the Performance Analytics page.

STEP 6: Track Sales Velocity
- View aggregated trends in the Sales View mapping historical quantity sold.

STEP 7: Assign Tasks & Monitor Workers
- Assign specific action items to registered workers.
- Monitor system usage and actions on the dedicated administrative logs page.

========================================================
9. MODULE-WISE WORKING
========================================================

--------------------------------------------------------
1. DASHBOARD OVERVIEW MODULE
--------------------------------------------------------

Purpose:
A focused view representing key statistics such as current stock levels, low/high counts, and ML accuracy.

--------------------------------------------------------
2. DATASET UPLOAD MODULE
--------------------------------------------------------

Purpose:
Allows dataset upload for catalog synchronization.

Process:
- Admin uploads a formatted CSV.
- File is saved in uploads as 'active_dataset.csv'.
- The global inventory system updates dynamically.

--------------------------------------------------------
3. MODEL TRAINING & MACHINE LEARNING
--------------------------------------------------------

Purpose:
Processes raw catalog data to find trends and evaluate classification models.

Process:
- Trigger training via the Train UI.
- Models (e.g., Random Forest) run locally via the ml_engine.
- Accuracy values directly inform strategies and performance views.

--------------------------------------------------------
4. FINANCIAL COST MATRIX
--------------------------------------------------------

Purpose:
Aggregates exact financial metrics (Cost vs. Price) for all items.

Process:
- Restricts view strictly to Admins to protect cost margins.
- Displays calculated insights on profitability per item.

--------------------------------------------------------
5. SALES VELOCITY ANALYTICS
--------------------------------------------------------

Purpose:
Tracks historical sales to inform optimization items.

Process:
- Extracts dates and quantities from the dataset.
- Compiles a graphical line chart mapping historical movement patterns.

--------------------------------------------------------
6. WORKER TASK MANAGEMENT
--------------------------------------------------------

Purpose:
Operational task coordination.

Process:
- Admins assign descriptions and targets.
- Workers receive tasks, complete them, and clear their queues.

========================================================
10. MACHINE LEARNING WORKFLOW
========================================================

The project follows the below machine learning workflow:

1. Dataset upload
2. Data preprocessing via ml_engine
3. Validation of historical sales data
4. Model selection (Random Forest, XGBoost)
5. Metric generation (Accuracy)
6. Strategy formulation based on classification 

========================================================
11. GENERAL WORKING FLOW OF THE PROJECT
========================================================

Start
  ->
Open Stratovia Nexus
  ->
Login (Admin or Worker)
  ->
Dashboard Check
  ->
(If Admin) Upload Latest CSV
  ->
Trigger Model Training
  ->
(If Worker) Check Tasks / Inventory
  ->
Analyze Sales Velocity / Cost Matrix
  ->
Assign / Complete Tasks
  ->
Logout
  ->
End

========================================================
12. DATABASE USAGE
========================================================

The project uses an SQLite database (users.db) for storing:

- Registration records
- Secure password hashes
- Task allocation and statuses
- Internal messages
- Complete system audit logs tracking timestamped actions

========================================================
13. HOW TO TRAIN MODELS
========================================================

To trigger model evaluation:

1. Login as admin
2. Upload a new `active_dataset.csv`
3. Navigate to the Machine Learning / Training tab
4. Review the data parameters visible on screen
5. Click the primary "Train Model" button
6. The accuracy and metrics will reflect on the Performance Analytics portal.

========================================================
14. ADVANTAGES OF THE PROJECT
========================================================

- Seamless data-driven inventory pipeline
- Clean, focused interface for both managerial and worker roles
- Predicts low stock levels utilizing statistical thresholds
- Reduces administrative overhead via a central communications hub
- Audit logs provide strong operational oversight

========================================================
15. TROUBLESHOOTING
========================================================

If the project is not running properly, check the following:

1. Make sure all Python packages are installed from requirements.txt.
2. Check whether up-to-date `active_dataset.csv` is correctly placed in `uploads/`.
3. Check if SQLite permissions are blocking `users.db` updates.
4. Ensure port 5000 is open and not blocked by another application.

Common solutions:
- Use `admin@gmail.com` / `admin123` for fallback access.
- Re-run `python init_db.py` if encountering SQL constraint errors.
- Confirm column names in the CSV match standard expected values (e.g. Received_Stock, Remaining_Stock).

========================================================
16. SAMPLE COMMANDS
========================================================

Install dependencies:
pip install -r requirements.txt

Initialize Schema:
python init_db.py

Run project:
python app.py

Open in browser:
http://127.0.0.1:5000/

========================================================
17. WHO CAN USE THIS PROJECT
========================================================

- Supply Chain Administrators
- Inventory Floor Workers
- Financial Analysts
- Machine Learning Evaluators

========================================================
18. CONCLUSION
========================================================

Stratovia Nexus is a sophisticated internal tool developed to improve 
inventory control and strategic decision-making using active data logging 
and machine learning analytics. Providing structured role management, unified 
datasets, and intelligent performance forecasting, the platform bridges the gap 
between high-level administrative insights and on-the-ground operational execution.

========================================================
END OF README
