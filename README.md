# SpeedCubing App
 
A simple speedcubing app, focused mainly on the backend and built with MySQL.
 
## Features
- Timer
- Multiple puzzle types
- Scrambles
- Penalties
- Algorithms, which can be linked to solves
- Permanent solve storage
- Multiple users
- Friendships
 
## Dependencies
- Python 3
- A running MySQL database with the app's tables already set up
- MySQL Connector/Python
- Flask
- python-dotenv
 
Install the Python packages:
```bash
pip install flask mysql-connector-python python-dotenv
```
 
## Installation
Make sure you have these files:
```
app.py
db.py
queries.py
templates/
    index.html
    reports.html
.env
```
 
You create the `.env` file yourself, in the same folder as `app.py`:
```
DB_HOST="[server]"
DB_PORT="[port, normally 3306]"
DB_USER="[database user]"
DB_NAME="[database name]"
DB_PASSWORD="[database user password]"
```
 
Do not commit your `.env` file, since it contains your password.
 
## Database Setup
`schema.sql` creates the tables and adds sample data.
 
**Warning:** it drops any existing tables with the same names, deleting their data.
 
1. Create a database:
```bash
mysql -u [database user] -p -e "CREATE DATABASE [database name];"
```
2. From the folder containing `schema.sql`, load it:
```bash
mysql -u [database user] -p [database name] < schema.sql
```
3. Use the same database name for `DB_NAME` in your `.env` file.
 
## Running the App
```bash
python app.py
```
Then open the local address shown in the terminal in your browser.

## AI Assistance
AI tools were used for a significant portion of the HTML and CSS
The main focus of our own work was the MySQL backend and connection through python.
We reviewed AI-assisted code.
 
## Authors
- Mason Groesbeck
- Peter Ukrainetz
- Daniel Stanchev
 
