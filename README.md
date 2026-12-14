\#Management System



A full-stack web application developed during my internship at IBIL Solutions.



\## Technologies Used



\*\*Backend\*\*

\- Python

\- Django REST Framework

\- PostgreSQL

\- Redis

\- Custom JWT Authentication



\*\*Frontend\*\*

\- React.js

\- JavaScript

\- Axios

\- CSS



\## Features



\- User registration and login

\- Custom JWT-based authentication

\- Access and refresh token management

\- Secure refresh token storage using HttpOnly cookies

\- Redis-based refresh session management

\- Refresh token rotation with atomic session updates

\- Authenticated dashboard

\- Profile image support

\- User logout

\- Automatic token refresh using Axios interceptors



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| POST | `/api/register/` | Register a new user |

| POST | `/api/login/` | Authenticate a user |

| GET | `/api/dashboard/` | Access the protected dashboard |

| POST | `/api/token/refresh/` | Refresh access token |

| POST | `/api/logout/` | Logout user |



\## Project Structure



```text

Course\_Management\_System/

├── cmsapiproj/

│   ├── apibackendapp/

│   └── cmsapiproj/

├── frontend/

└── README.md

```



\## Security



\- Passwords are handled using Django's password hashing.

\- JWT tokens are signed using HMAC-SHA256.

\- Refresh tokens are stored as hashes in Redis.

\- Refresh token rotation uses an atomic Redis operation.

\- Refresh tokens are transmitted using HttpOnly cookies.



\## Project Status



Core authentication and dashboard functionality implemented and tested.



