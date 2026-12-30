 # LUXORA – Clothing and Accessories Store
LUXORA – clothing and accessories store with role-based access control

## 1. About the Project
LUXORA is an online clothing and accessories store. Users can log in and view available products and their orders. The application has three roles: Admin, Employee and Customer. Each role has different permissions and access to different parts of the website.

## 2. How to Run It
1. Download or clone the project.
2. Create a virtual environment.
3. Install the dependencies using `pip install -r requirements.txt`.
4. Run the application using `flask --app app run --debug`.
5. Open `http://127.0.0.1:5000` in your browser.
6. Run the tests using `pytest -v`.

Test accounts: Roel / ad123min (admin), Samuel / sam345 (employee), ana / ana09008 (customer), ben / 12we34 (customer).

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

![Ana opens Ben's order](screenshots/before/before_ana_order3.png)
![Samuel opens the admin page](screenshots/before/before_samuel_admin.png)

## 6. Fix It: The Defense
To protect the application, we use Role-Based Access Control (RBAC).
Each user has a specific role, and the system checks that role before allowing access to different functions.
This prevents Customers and Employees from accessing admin pages. Only the Admin can use administrative functions.

The application now also checks who owns the order before showing it, so a customer can only view their own orders.
When a user does not have permission, the server returns 403 Forbidden.
Every access attempt is recorded in the file access.log.

![Ana can still open her own order](screenshots/after/after_ana_own_order.png)
![Ana gets 403 on Ben's order](screenshots/after/after_ana_order3_403.png)
![Samuel gets 403 on the admin page](screenshots/after/after_samuel_admin_403.png)

## 7. Tests
We test the application to make sure that login and access permissions work correctly.

- Ana opens her own order (`/orders/1`): expected result 200 (Allowed).
- Ana tries to open Ben's order (`/orders/3`): expected result 403 (Forbidden).
- Samuel tries to open `/admin`: expected result 403 (Forbidden).
- Admin opens `/admin`: expected result 200 (Allowed).

![All tests passed](screenshots/after/after_pytest.png)

## 8. Residual Risks
Even with access control, some risks may still exist, such as weak passwords, stolen accounts or other security problems.
In the future, the application could be improved with stronger authentication and additional security features.