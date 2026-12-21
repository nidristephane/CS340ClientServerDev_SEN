CS-340 Client/Server Development - Project Reflection 

 

1- About This Project 

This project involved creating a full-stack web application for Grazioso Salvare, an animal rescue training company. The solution includes a reusable CRUD Python module for MongoDB database operations and an interactive dashboard for visualizing animal shelter data. 

 

2- Question 1: How do we write programs that are maintainable, readable, and adaptable? 

 

A-Modular Design 

The CRUD Python module (' CRUD_Python_Module .py') demonstrates modularity by separating database operations into their own class. The 'AnimalShelter' class encapsulates all MongoDB interactions, making the code organized and focused on a single responsibility. Each method (create, read, update, delete) handles one specific operation, which makes the code easier to understand and debug. 

 

B- Clear Documentation 

I included docstrings for each method explaining what the function does, what arguments it accepts, and what it returns. This documentation helps other developers understand the code without having to read through every line. 

 

C- Error Handling 

The module includes try-except blocks to catch PyMongo errors gracefully. Instead of crashing when something goes wrong, the code returns meaningful error messages and appropriate default values (like False or empty lists). 

 

 

 

D- Advantages of the CRUD Module Approach 

Using a separate CRUD module to connect the dashboard widgets to the database provided several advantages: 

 

i. Separation of Concerns: The dashboard code focuses on the user interface and visualization, while database logic stays in the CRUD module. This makes both easier to maintain. 

  

ii. Reusability: The same 'AnimalShelter' class can be imported into any Python application that needs to interact with the same database. The dashboard imported it with just one line: 'from CRUD_Python_Module.py import AnimalShelter'. 

  

iii. Testability: I could test the CRUD operations independently using the test script before integrating with the dashboard. This made debugging much simpler. 

  

iv. Flexibility: If the database connection details or query logic need to change, I only modify the CRUD module. The dashboard code remains untouched. 

 

 

E- Future Uses for the CRUD Module 

This CRUD module could be adapted for many future applications: 

  

- Mobile Applications: A backend API could use the same CRUD module to serve data to mobile apps 

- Command-Line Tools: Administrative scripts for batch data operations 

- Different Dashboards: Other visualization tools or reporting systems 

- Data Migration: Scripts to move data between databases 

- API Development: Flask or FastAPI web services could use the same database layer 

  

The key is that by making the database layer generic and well-documented, it becomes a building block for many different applications. 

 

 

3- Question 2: How do we approach a problem as a computer scientist? 

Computer scientists approach problems systematically by breaking them down into smaller, manageable pieces and using established methodologies to find solutions. 

 

    My Approach to the Grazioso Salvare Project 

 

When approaching the database and dashboard requirements, I followed these steps: 

 

i. Requirements Analysis: First, I carefully studied what Grazioso Salvare needed. They wanted to identify dogs suitable for different rescue training types (water rescue, mountain rescue, disaster tracking). This meant understanding the data attributes that matter: breed, age, sex, and location. 

  

ii. Data Modeling: I examined the Austin Animal Center dataset to understand its structure. I identified which fields (like 'animal_type', 'breed', 'sex_upon_outcome', 'age_upon_outcome_in_weeks') would be needed for filtering. 

  

iii. Modular Implementation: I built the solution in layers: 

   - First, the CRUD module to handle all database operations 

   - Then, the dashboard interface with interactive filters 

   - Finally, the visualization components (data table, pie chart, map) 

  

iv. Iterative Testing: After each component was built, I tested it independently before integrating with other components. 

 

 

 

    How This Differed from Previous Assignments 

  

This project was different from earlier coursework in several ways: 

  

- Real-World Context: Unlike academic exercises with artificial requirements, this project simulated a real client with practical business needs. The filtering criteria came from actual rescue dog training requirements. 

  

- Full Stack Integration: Previous assignments often focused on one layer (just database queries or just Python programming). This project required connecting multiple technologies: MongoDB, Python, Dash. 

  

- User-Centered Design: The dashboard had to be intuitive for non-technical users at Grazioso Salvare. I had to think about user experience, not just functionality. 

  

- Scalability Considerations: The CRUD module was designed to handle varying amounts of data efficiently, using MongoDB queries rather than loading all data and filtering in Python. 

 

 

    Techniques for Future Database Projects 

		For future database projects to meet client requests, I would use these strategies: 

 

i. Start with User Stories: Understand what the client wants to accomplish, not just what data they have. 

ii. Design the Schema First: Plan the data model before writing any code. 

iii. Build Reusable Components: Create modular code that can be tested independently. 

iv. Use Appropriate Indexing: Ensure database queries are optimized for common access patterns. 

v. Implement Security Early: Include authentication and authorization from the start, not as an afterthought. 

vi. Plan for Growth: Design systems that can scale as data volumes increase. 

 

4- Question 3: What do computer scientists do, and why does it matter? 

 

Computer scientists solve real-world problems by designing and building software systems that process, store, and analyze data. We bridge the gap between raw data and actionable insights. 

	A- What We Do 

Computer scientists work on: 

    Problem Analysis: Understanding what needs to be solved and breaking it into technical requirements 

    System Design: Creating architectures that are efficient, scalable, and maintainable 

    Implementation: Writing code that transforms designs into working software 

    Data Management: Organizing and storing information so it can be retrieved and analyzed effectively 

    User Interface Design: Making complex systems accessible to non-technical users 

 

 

	B- Why It Matters 

 

The work we do as computer scientists enables organizations to: 

- Make data-driven decisions 

- Automate repetitive tasks 

- Scale operations without proportionally increasing staff 

- Gain insights that would be impossible to obtain manually 

 

 

 

 

 

	C- How This Project Helps Grazioso Salvare 

 

For Grazioso Salvare specifically, this dashboard project provides significant value: 

  

i. Faster Animal Identification: Without this tool, staff would need to manually search through thousands of shelter records to find dogs matching rescue training criteria. The dashboard filters results instantly. 

  

ii. Better Decision Making: The interactive filters allow staff to quickly compare dogs for different rescue specialties. The pie chart helps them understand breed distributions, and the map shows animal locations. 

  

iii. Reduced Training Costs: By accurately identifying dogs with the right characteristics before training begins, Grazioso Salvare can focus resources on animals most likely to succeed. This reduces wasted training investment on unsuitable candidates. 

  

iv. Scalability: As more animal shelters partner with Grazioso Salvare, the same dashboard can be connected to additional data sources. The CRUD module's design makes this expansion straightforward. 

  

v. Data Preservation: All animal records are stored persistently in MongoDB. Historical data can be analyzed to improve selection criteria over time. 

  

vi. Accessibility: The web-based dashboard can be accessed by multiple staff members simultaneously from any computer with a browser. This democratizes access to data that might otherwise be locked in spreadsheets on one person's computer. 

  

In essence, computer scientists take complex data and make it useful. For Grazioso Salvare, that means saving time, reducing costs, and ultimately helping train more rescue dogs to save lives. 

 

				Technologies Used 

 

MongoDB: NoSQL database for storing animal shelter data 

- Python: Programming language for backend logic 

- PyMongo: MongoDB driver for Python 

- Dash/Plotly: Web application framework for interactive dashboards 

- Dash Leaflet: Map visualization component 

- Pandas: Data manipulation and analysis 

 
