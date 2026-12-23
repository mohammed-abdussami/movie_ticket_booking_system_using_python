🎬 SAMI Theater – Movie Ticket Booking System

📌 Project Overview

SAMI Theater – Movie Ticket Booking System is a console-based application developed using Python. It provides a simple ticket booking management system that allows users to manage movies, configure ticket prices and seat availability, book movie tickets, generate bills, and view booking details.

The main objective of this project is to simulate the basic operations of a movie theater ticket booking system using Python programming.

This project is developed as a Python programming practice project to strengthen my understanding of programming fundamentals, especially lists, nested lists, loops, conditional statements, indexing, and list manipulation.

✨ Features

The application provides the following functionalities:

 1. Add Movies / Shows
- Add new movies to the theater.
- Set the total number of seats for each movie.
- Configure the ticket price.
- Automatically creates five showtime slots for every newly added movie.
- Prevents adding a movie that already exists in the movie list.
- Checks that the entered seat quantity and ticket price are positive.

 2. Manage Seats & Book Tickets
- View the available movies in the theater.
- Select a movie for ticket booking.
- Choose from five predefined showtime slots.
- View available seats for the selected movie and showtime.
- Select preferred seat numbers for booking.
- Automatically removes booked seats from the availability list for that particular showtime.
- Calculate the ticket amount based on the number of tickets and movie price.
- Generate a bill containing booking details.

 3. Modify Movies (Seats & Prices)
- Modify the seat capacity of an existing movie.
- Increase or decrease the total number of seats.
- Modify the movie ticket price.
- Update both seat capacity and ticket price together.
- Prevent decreasing the seat capacity when seats beyond the new capacity have already been booked.
- Update seat availability while preserving existing bookings.

 4. View Bookings
- Display all available booking records.
- View the booked movie name.
- View the number of tickets booked.
- View the total ticket amount.
- View the selected showtime.
- View the booked seat numbers.

 5. Delete Movies / Shows
- Display the movies currently available in the theater.
- Select a movie to delete.
- Ask for confirmation before deleting.
- Remove the selected movie along with its seat capacity, ticket price, and seat availability information.

 6. Exit
- Provides an option to exit the application.
- Displays a thank-you message when the user exits.

 🕒 Available Showtimes

Each movie has five predefined showtime slots:

| Option | Showtime |
|---|---|
| 1 | 8:00 AM – 11:00 AM |
| 2 | 11:30 AM – 2:30 PM |
| 3 | 3:00 PM – 6:00 PM |
| 4 | 6:30 AM – 9:30 PM |
| 5 | 10:00 PM – 1:00 AM |

Each showtime maintains its own seat availability. Booking a seat in one showtime does not automatically make that seat unavailable in another showtime.

 ⚙️ Technologies Used

- Programming Language: Python
- Python Version: Python 3.x
- Development Environment: Python IDLE / Visual Studio Code
- Version Control: Git
- Code Hosting: GitHub

 🧠 Python Concepts Used

This project helped me understand and apply several fundamental Python concepts:

- Variables and Data Types
- Lists and Nested Lists
- List Methods (append(), remove(), pop(), copy())
- Conditional Statements (if, elif, else)
- Loops (for and while)
- Nested Loops
- List Indexing and Slicing Concepts
- List Traversal
- List Comprehensions
- User Input and Output (input() and print())
- Type Conversion (int())
- String Formatting (f-strings)
- Membership Operators (in and not in)
- List Searching (index())
- Logical Operators (and and or)
- Break Statements
- Basic Data Management Using Multiple Lists

 🚀 How to Run the Project

Follow these steps to run the project on your local machine.

Step 1: Clone the repository

bash
' git clone YOUR_GITHUB_REPOSITORY_URL '


Step 2: Navigate to the project directory

bash
' cd movie_ticket '


Step 3: Run the Python application

bash
' python movie.py '


Step 4: Choose an option from the main menu

' The application displays the following menu: '

text
==================================================
 1. Add Movie / Shows
 2. Manage Seats
 3. Modify Movies (Prices and Seats)
 4. View Booking
 5. Delete Shows / Movies
 6. Exit
==================================================
Choose one Option (1-6):


Select the required option and follow the instructions displayed in the terminal.

 💻 Sample Booking Demonstration

Here is an example of booking tickets using the application.

Movie: Tiger  
Ticket Price: 250  
Number of Tickets: 10  
Showtime: 8:00 AM – 11:00 AM  
Selected Seats: 1, 2, 3, 4, 5, 11, 12, 13, 14, 15

Generated Bill:

text
********** Generate Bill **********
=========== SAMI Theater ===========

Movie          Seat       Amount       Timings

tiger          10         2500         8:00 AM - 11:00 AM

The Seats You Booked Are:
[1, 2, 3, 4, 5, 11, 12, 13, 14, 15]


The application calculates the total ticket amount using:

Total Amount = Number of Tickets × Ticket Price

For example:

text
10 × 250 = 2500


 📂 Project Structure

text
movie_ticket/
│
├── movie.py       # Main Python application
│
└── README.md      # Project documentation

 🎯 Learning Objectives

Through this project, I aimed to improve my practical Python programming skills by developing a real-world-inspired application.

Some of the important things I learned while building this project are:

- Managing multiple lists and nested lists.
- Understanding how to maintain separate seat availability for different showtimes.
- Implementing ticket booking logic.
- Updating and managing existing movie information.
- Performing add, modify, view, and delete operations.
- Working with user input and menu-driven applications.
- Understanding how different Python concepts work together in a practical project.

 🔮 Future Improvements

The following improvements can be considered for future versions:

- Add permanent data storage using files or a database.
- Implement better input validation and error handling.
- Introduce functions to make the code more modular and maintainable.
- Add customer details and booking IDs.
- Implement ticket cancellation functionality.
- Improve the billing format.
- Develop a graphical user interface (GUI) or web-based interface.

 👨‍💻 Developer

**Mohammed Abdus Sami**

Python Developer | Computer Science Engineering Graduate

This project represents my practical learning and understanding of Python programming. I will continue improving it by implementing new features and following better programming practices.



⭐ If you find this project interesting, feel free to explore the code and share your feedback.
