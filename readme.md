# Flask Task Manager 🚀

A modern, responsive task management web application built with Flask, designed to run in a Linux development container.

## 🌟 Features

- ✅ Create, read, update, and delete tasks (CRUD operations)
- ✅ Mark tasks as completed/incomplete
- ✅ **Persistent storage with SQLite database**
- ✅ RESTful API endpoints
- ✅ Responsive Bootstrap UI with Font Awesome icons
- ✅ Interactive JavaScript functionality
- ✅ Development container ready
- ✅ Health check endpoint

## 🛠️ Technologies Used

- **Backend**: Python 3.11, Flask 2.3, SQLite3
- **Frontend**: HTML5, Bootstrap 5, JavaScript
- **Icons**: Font Awesome 6
- **Templating**: Jinja2
- **Database**: SQLite (local persistent storage)
- **Development**: VS Code Dev Container

## 🚀 Quick Start with Dev Container

### Prerequisites
- Docker installed on your system
- VS Code with Dev Containers extension

### Steps
1. **Open in VS Code**: Open this project in VS Code
2. **Reopen in Container**: When prompted, click "Reopen in Container" or:
   - Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
   - Type "Dev Containers: Reopen in Container"
   - Select it and wait for the container to build

3. **Start the Application**: Once the container is ready, run:
   ```bash
   ./run.sh
   ```
   Or manually:
   ```bash
   python app.py
   ```

4. **Access the App**: Open your browser and navigate to:
   - **Main App**: http://localhost:5000
   - **Health Check**: http://localhost:5000/health
   - **API Endpoints**: http://localhost:5000/api/tasks

## 🐳 Alternative: Docker Compose

If you prefer Docker Compose over dev containers:

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d

# Stop
docker-compose down
```

## 📁 Project Structure

```
test_app/
├── .devcontainer/          # Dev container configuration
│   └── devcontainer.json
├── .vscode/               # VS Code configuration
│   └── launch.json        # Debug configurations
├── templates/              # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   └── about.html
├── app.py                  # Main Flask application
├── db_utils.py            # Database management utility
├── tasks.db               # SQLite database (auto-created)
├── requirements.txt        # Python dependencies
├── run.sh                 # Startup script
├── docker-compose.yml     # Docker Compose configuration
├── Dockerfile            # Docker image definition
├── .env                  # Environment variables
├── .gitignore           # Git ignore rules
└── readme.md            # This file
```

## 🔌 API Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| `GET` | `/api/tasks` | Get all tasks | - |
| `POST` | `/api/tasks` | Create a new task | `{"title": "Task title"}` |
| `PUT` | `/api/tasks/:id` | Update a task | `{"title": "New title", "completed": true}` |
| `DELETE` | `/api/tasks/:id` | Delete a task | - |
| `GET` | `/health` | Health check | - |

### Example API Usage

```bash
# Get all tasks
curl http://localhost:5000/api/tasks

# Create a new task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Flask"}'

# Update a task
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete a task
curl -X DELETE http://localhost:5000/api/tasks/1
```

## 🎨 Screenshots

The application features:
- **Dashboard**: Clean task overview with completion status
- **Add Tasks**: Modal dialog for creating new tasks
- **Interactive UI**: Click to complete tasks, delete functionality
- **Responsive Design**: Works on desktop and mobile devices

## 🔧 Development

### Local Development (without containers)

1. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

### Environment Variables

The application supports the following environment variables (defined in `.env`):

- `FLASK_ENV`: Environment mode (development/production)
- `FLASK_DEBUG`: Enable debug mode (1/0)
- `PORT`: Server port (default: 5000)
- `HOST`: Server host (default: 0.0.0.0)

## 💾 Database Management

The application uses SQLite for persistent storage. A utility script is provided for database management:

### View all tasks
```bash
python db_utils.py view
```

### Reset database to default state
```bash
python db_utils.py reset
```

### Clear all tasks
```bash
python db_utils.py clear
```

### Database Details
- **File**: `tasks.db` (auto-created on first run)
- **Location**: Project root directory
- **Schema**: Single `tasks` table with columns: `id`, `title`, `completed`, `created_at`
- **Persistence**: All tasks survive server restarts and page refreshes

## 🧪 Testing the Application

### Manual Testing
1. Open http://localhost:5000
2. Try creating, completing, and deleting tasks
3. Refresh the page - tasks should persist
4. Restart the server - tasks should still be there
5. Test the responsive design on different screen sizes
6. Check the About page for feature overview

### API Testing
Use curl, Postman, or any REST client to test the API endpoints listed above.

## 🚀 Deployment

For production deployment, consider:
- Using a production WSGI server like Gunicorn
- Migrating to PostgreSQL or MySQL for better concurrency
- Implementing user authentication and multi-user support
- Adding database migrations (e.g., Alembic)
- Setting up proper logging and monitoring
- Configuring environment-specific settings
- Adding database backups

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Commit: `git commit -am 'Add some feature'`
5. Push: `git push origin feature-name`
6. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Common Issues

**Port already in use**:
```bash
# Kill process using port 5000
lsof -ti:5000 | xargs kill -9
```

**Container build issues**:
- Ensure Docker is running
- Try rebuilding: `Ctrl+Shift+P` → "Dev Containers: Rebuild Container"

**Dependencies not installing**:
- Check Python version compatibility
- Verify requirements.txt is present

---

**Happy Coding! 🎉**