# EduCore LMS API

EduCore is a robust backend API for a Learning Management System. It allows instructors to create, manage, and secure online courses while handling user authentication and data relationships.

Built with modern Python tools for high performance and scalability.

## Tech Stack
* **Framework:** FastAPI (Python)
* **Database:** SQLModel (SQLite for Dev / PostgreSQL compatible)
* **Authentication:** JWT (JSON Web Tokens) & Passlib (Bcrypt hashing)
* **Documentation:** Swagger UI (Automatic)

##  Key Features
* **User Management:** Secure Registration and Login (OAuth2).
* **Course Management:** Full CRUD (Create, Read, Update, Delete) for courses.
* **Security:**
    * Password hashing with Bcrypt.
    * JWT Token-based authentication.
    * **Ownership Logic:** Users can only modify/delete their own courses.
* **Search & Filtering:** (Ready for implementation).

##  Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/educore-lms.git](https://github.com/YOUR_USERNAME/educore-lms.git)
    cd educore-lms
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Server**
    ```bash
    python -m uvicorn app.main:app --reload
    ```

5.  **Access Documentation**
    * Open your browser to: `http://127.0.0.1:8000/docs`
    * Use the "Authorize" button to login with your registered user credentials.

##  API Endpoints

### **Authentication**
* `POST /register` - Create a new user account.
* `POST /login` - Get an access token (JWT).

### **Courses**
* `GET /courses/` - List all available courses (Public).
* `POST /courses/` - Create a new course (Protected).
* `PATCH /courses/{id}` - Update course details (Owner only).
* `DELETE /courses/{id}` - Remove a course (Owner only).

---
*Created by [Bernard Akinfela]*
