# Voting System with RESTful APIs

A simple digital voting system built with Django REST Framework that allows voters to cast their votes through a C# console application. The system uses voter's first name as username and ID number as password for authentication.

## Features

- **Secure Authentication**: Login using first name (username) and ID number (password)
- **Role-based Access**: Admin and Voter roles with different permissions
- **One Vote Per User**: Each voter can only cast one vote
- **RESTful APIs**: Clean API endpoints for login and voting
- **Admin Dashboard**: Django admin interface for managing voters and viewing results
- **C# Console Client**: Desktop application for voting

## System Architecture

```
┌─────────────────┐     HTTP/JSON     ┌─────────────────┐
│  C# Console App │ ◄──────────────► │ Django REST API │
│                 │                   │                 │
│ - Login         │                   │ - Authentication│
│ - Vote          │                   │ - Vote Storage  │
│ - Results       │                   │ - Admin Panel   │
└─────────────────┘                   └─────────────────┘
                                              │
                                              ▼
                                      ┌─────────────┐
                                      │   SQLite    │
                                      │  Database   │
                                      └─────────────┘
```

## Project Structure

```
voting_system/
├── voting/                     # Main Django app
│   ├── models.py              # Voter and Vote models
│   ├── serializers.py         # REST API serializers
│   ├── views.py               # API endpoints
│   ├── admin.py               # Django admin configuration
│   ├── urls.py                # App URL patterns
│   └── management/            # Custom management commands
│       └── commands/
│           └── create_superuser.py
├── voting_system/             # Django project settings
│   ├── settings.py            # Project settings
│   ├── urls.py                # Root URL configuration
│   └── wsgi.py                # WSGI configuration
├── VotingClient/              # C# console application
│   └── Program.cs             # Main C# voting client
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- .NET 6.0+ (for C# client)
- pip (Python package manager)

### 1. Clone Repository
```bash
git clone <repository-url>
cd voting_system
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)
```bash
python manage.py create_superuser --username=admin --password=12345678
```

### 6. Start Development Server
```bash
python manage.py runserver
```

The API will be available at: `http://127.0.0.1:8000/`

## API Endpoints

### Authentication
- **POST** `/api/login/`
  ```json
  {
    "username": "john",
    "password": "123456789"
  }
  ```
  **Response:**
  ```json
  {
    "message": "Login successful",
    "role": "voter",
    "has_voted": false
  }
  ```

### Voting
- **POST** `/api/vote/`
  ```json
  {
    "username": "john",
    "candidate": "Candidate Name"
  }
  ```
  **Response:**
  ```json
  {
    "message": "john voted for Candidate Name"
  }
  ```

## Models

### Voter Model
```python
class Voter(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=100, unique=True)  # First name in ID
    role = models.CharField(max_length=10, choices=[('admin', 'Admin'), ('voter', 'Voter')])
    has_voted = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
```

### Vote Model
```python
class Vote(models.Model):
    voter = models.OneToOneField(Voter, on_delete=models.CASCADE)
    candidate = models.CharField(max_length=100)
```

## C# Console Application

### Setup
1. Create new C# console project
2. Install HttpClient NuGet package
3. Use the provided `Program.cs` code

### Usage
```bash
dotnet run
```

The application will:
1. Prompt for username (first name)
2. Prompt for password (ID number)
3. Authenticate with Django API
4. Allow voting if user is a voter and hasn't voted yet
5. Display admin message if user is admin

## Admin Interface

Access the Django admin at: `http://127.0.0.1:8000/admin/`

### Default Admin Credentials
- **Username**: admin
- **Password**: 12345678

### Admin Features
- View all registered voters
- Check voting status
- View all cast votes
- Manage voter accounts
- Generate voting statistics

## Usage Flow

### For Voters
1. Launch C# console application
2. Enter first name (username)
3. Enter ID number (password)
4. If authenticated and haven't voted:
   - Enter preferred candidate name
   - Vote is recorded and user is marked as voted
5. If already voted: Display "already voted" message

### For Admins
1. Login through C# app or Django admin
2. Access Django admin panel for full system management
3. View voting results and statistics
4. Manage voter accounts

## Security Features

- Password hashing using Django's built-in system
- One vote per voter enforcement
- Role-based access control
- CSRF protection for admin interface
- Input validation and sanitization

## Development Commands

### Create New Voter
```python
from voting.models import Voter
voter = Voter.objects.create_user(
    username="john",
    password="123456789",
    role="voter"
)
```

### Check Vote Counts
```python
from django.db.models import Count
from voting.models import Vote

results = Vote.objects.values('candidate').annotate(
    vote_count=Count('candidate')
).order_by('-vote_count')
```

### Reset Voting Status
```python
from voting.models import Voter, Vote
Vote.objects.all().delete()
Voter.objects.update(has_voted=False)
```

## Testing

### Test API Endpoints
```bash
# Login test
curl -X POST http://127.0.0.1:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john","password":"123456789"}'

# Vote test
curl -X POST http://127.0.0.1:8000/api/vote/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john","candidate":"Candidate A"}'
```

## Troubleshooting

### Common Issues

1. **"Voter object has no attribute 'is_staff'"**
   - Ensure your Voter model extends both `AbstractBaseUser` and `PermissionsMixin`
   - Run migrations after model changes

2. **"Invalid credentials" on login**
   - Verify username and password are correct
   - Check that user exists in database

3. **"You have already voted"**
   - Each voter can only vote once
   - Reset voting status if needed for testing

### Reset Development Database
```bash
rm db.sqlite3
rm voting/migrations/0*.py
python manage.py makemigrations
python manage.py migrate
python manage.py create_superuser --username=admin --password=12345678
```

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions and support, please open an issue in the repository.