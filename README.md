📌 Project Title

CRM System using Python + JSON Server<br>
---

📖 Description <br><br>

This project is a lightweight Customer Relationship Management (CRM) system built using Python as the backend logic and JSON Server as the data storage layer.<br>

Instead of using a heavy SQL database, all customer details are stored in a JSON file, which acts as a mock database and can be served via JSON Server. This makes the system easy to set up, portable, and ideal for learning Python + API interaction.<br>

The CRM system allows users to create, read, update, and delete (CRUD) customer records by interacting with the JSON Server through Python scripts.
<br><br>

---

✨ Key Features<br>

👤 Customer Management – Add, edit, delete, and view customer details (Name, Email, Phone, Address).
<br>
🔍 Search & Filter – Retrieve specific customers by ID or keyword.
<br>
📂 JSON Storage – All customer data stored in db.json (mock database).
<br><br>

----features will be added <br>
🌐 REST API Interaction – Python communicates with JSON Server via HTTP requests.
<br>
📑 Export/Import – Export JSON data to CSV/Excel for reporting.
<br>
🔐 Authentication (Optional) – Add token-based authentication for secure access.
<br><br>


---

🛠️ Tech Stack<br>

Language: Python<br>

Backend: JSON Server (db.json as mock DB)<br><br>





---

🚀 Installation & Setup<br>

1. Clone the repository
<br>
git clone https://github.com/your-username/CRM-Python-JSON.git
cd CRM-Python-JSON<br>

2. Install dependencies<br>

pip install -r requirements.txt<br>

3. Install JSON Server (Node.js required)<br>

npm install -g json-server<br>

4. Start JSON Server<br>

json-server --watch db.json --port 3000<br>

5. Run the Python CRM script

python crm.py<br>
<br>

---

🎯 Example API Endpoints (via JSON Server)<br>

GET http://localhost:3000/customers → Get all customers<br>

GET http://localhost:3000/customers/1 → Get customer by ID<br>

POST http://localhost:3000/customers → Add new customer<br>

PUT http://localhost:3000/customers/1 → Update customer details<br>

DELETE http://localhost:3000/customers/1 → Delete a customer
<br><br>


---

🎯 Use Cases<br><br>

Small businesses wanting a simple CRM without databases.<br>

Students learning Python + REST API interaction.
<br>
Demo project for GitHub portfolio.<br><br>


---

📌 Future Enhancements<br>

Add Flask/Django frontend for web-based CRM.<br>

Implement JWT Authentication for secure access.<br>

Add analytics dashboard for customer insights.<br>

Deploy JSON Server & Python CRM on Docker/Cloud.<br>



---

🙋About Developer<br>
🧑‍💻Ajay Jaiswar, 📍 Mumbai, Maharashtra 📑https://fsdajay.github.io/AJAY-FSD-48/
🔗Python-Web Developed | React.JS Developed | Frontend  Developer|  Backend Developer | MySQL<br>
<br>
🤝Working Nature<br>
love work with someone if, possible sharing knowledge and Deriving vast development<br>
<br>
⭐ If you like my work , please give a star
<br>
<br>
😀💪🤝 Thankyou for your time for viewing my work🏅🫡

