**🚌 Online Bus Booking System (Python + MySQL)**

An **Online Bus Booking System** developed using **Python** and
**MySQL** that allows passengers to book bus tickets, manage
reservations, and enables service providers to manage buses, routes, and
passenger records.

This project demonstrates a **database-driven booking system** with both
**user operations** and **service provider management features**.

**📌 Features**

**Passenger Features**

-   Book a bus ticket

-   View booked ticket details

-   Modify / change ticket information

-   View travel information

**Bus Service Provider Features**

-   Add new buses

-   Add routes for buses

-   Add new services

-   View passenger tickets

-   Manage bus records

**🛠 Technologies Used**

-   **Python** -- Application logic

-   **MySQL** -- Database management

-   **MySQL Connector for Python** -- Database connectivity

-   **CLI (Command Line Interface)** -- User interaction

**🗄 Database Structure**

The system uses MySQL tables to store information such as:

-   **Buses** -- Bus details and capacity

-   **Routes** -- Source and destination

-   **Services** -- Bus service schedules

-   **Passengers** -- Passenger information

-   **Tickets** -- Booking details

**⚙ Installation**

**1️. Clone the repository**

git clone
https://github.com/your-username/online-bus-booking-system.git\
cd online-bus-booking-system

**2️. Install dependencies**

Make sure Python is installed.\
Install MySQL connector if required.

pip install mysql-connector-python

**3️. Setup MySQL Database**

1.  Create a database in MySQL:

CREATE DATABASE bus_booking;

2.  Import the SQL schema file (if provided).

3.  Update database credentials in the Python file:

host=\"localhost\"\
user=\"your_username\"\
password=\"your_password\"\
database=\"bus_booking\"

**▶ Running the Project**

Run the main Python file:

python main.py

Follow the **menu options** in the terminal to:

-   Book tickets

-   View tickets

-   Modify tickets

-   Manage buses and services

**🎯 Learning Objectives**

This project helps understand:

-   Python database connectivity

-   CRUD operations using MySQL

-   Menu-driven programs

-   Basic database design

-   Real-world booking system logic

**🚀 Future Improvements**

-   Add **GUI using Tkinter**

-   Implement **online payment system**

-   Add **user login & authentication**

-   Convert to **web application (Flask/Django)**

**👨‍💻 Author**

Developed by **Shivansh Kumar Singh**
