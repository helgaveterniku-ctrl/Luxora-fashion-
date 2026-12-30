# Luxora-fashion-
LUXORA – clothing and accessories store with role-based access control
# LUXORA – Access Control Project

# LUXORA – Clothing and Accessories Store

## 1. About the Project
LUXORA is an online clothing and accessories store. Users can log in and view available products and their orders. The application has three roles: Admin, Employee and Customer. Each role has different permissions and access to different parts of the website.

## 2. How to Run It
1. Download or clone the project.
2. Create a virtual environment.
3. Install Flask using `pip install flask`.
4. Run the application using `flask --app app run --debug`.
5. Open `http://127.0.0.1:5000` in your browser.

## 3. Threat Model
This section describes what needs to be protected in the application and who might try to access it without permission.

### 3.1 Assets
- User accounts.
- Customer information.
- Passwords.
- Customer orders.

### 3.2 Opponents
- **Opponent 1 (Outsider Customer):** A customer who can view other customers' orders by changing the order ID in the URL.
- **Opponent 2 (Insider Employee):** An employee who tries to access the admin page without having permission.

## 4. Security Policy
The application uses different permissions for each user role.
- **Admin:** Can access the admin page and manage the application.
- **Employee:** Can log in and access the features allowed for employees.
- **Customer:** Can log in, view products and check their orders.

Only users with the Admin role can access admin functions. Employees and Customers cannot access these functions.

## 5. Break It: The Naive Version and the Attack
In the naive version, Ana logged in as a customer, opened `/orders/1` and changed the ID to `/orders/3`. She could see Ben's order, including his product, address and phone number.
Samuel logged in as an employee, opened `/admin` and could see all orders and customer phone numbers.
This happened because the application only checked if the user was logged in, without checking who owned the order or what role the user had.

![Ana opens Ben's order](screenshots/before/EMRI.png)
![Samuel opens the admin page](screenshots/before/EMRI.png)

## 6. Fix It: The Defense
To protect the application, we use Role-Based Access Control (RBAC).
Each user has a specific role, and the system checks that role before allowing access to different functions.
This prevents Customers and Employees from accessing admin pages. Only the Admin can use administrative functions.


![Ana gets 403](screenshots/after/EMRI.png)
![Samuel gets 403](screenshots/after/EMRI.png)

## 7. Tests
We test the application to make sure that login and access permissions work correctly.


- Logging in with different user accounts.
- Checking the Admin, Employee and Customer roles.
- Trying to access admin pages as a Customer.
- Trying to access admin pages as an Employee.
- Checking that only the Admin can access admin functions.

![4 tests passed]

## 8. Residual Risks
Even with access control, some risks may still exist, such