# Coffee Machine Challenge

A full-stack application for managing a coffee machine, built with FastAPI (Python) backend and Vue.js frontend.

## Features

### Backend (FastAPI)
- ✅ Make Espresso (8g coffee, 24ml water)
- ✅ Make Double Espresso (16g coffee, 48ml water)
- ✅ Make Americano (16g coffee, 148ml water)
- ✅ Check machine status
- ✅ Fill water container
- ✅ Fill coffee container
- ✅ Human-readable error messages
- ✅ Multiple storage backends (in-memory, file-based) with easy switching
- ✅ Comprehensive unit tests
- ✅ Docker support

### Frontend (Vue.js)
- ✅ Beautiful, modern UI with gradient design
- ✅ Buttons for making different coffee types
- ✅ Real-time status display with progress bars
- ✅ Input fields for filling containers
- ✅ Message display system for API responses
- ✅ Responsive design
- ✅ Docker support

### Additional Features
- ✅ Postman collection for API testing
- ✅ Comprehensive test coverage
- ✅ Docker Compose setup for easy deployment

## Project Structure

```
coffee_machine/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application
│   │   ├── models.py            # Pydantic models
│   │   ├── coffee_machine.py    # Coffee machine business logic
│   │   └── storage.py            # Storage abstraction layer
│   ├── tests/
│   │   ├── test_coffee_machine.py
│   │   ├── test_storage.py
│   │   └── test_api.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── docker-compose.yml           # Main docker-compose for both services
├── postman_collection.json      # Postman collection
└── README.md
```

## Prerequisites

- Docker and Docker Compose (recommended)
- OR Python 3.11+ and Node.js 18+ (for local development)

## Quick Start with Docker (Recommended)

1. **Clone or navigate to the project directory:**
   ```bash
   cd coffee_machine
   ```

2. **Start both backend and frontend services:**
   ```bash
   docker-compose up --build
   ```

3. **Access the application:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Local Development

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Run tests:**
   ```bash
   pytest
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the development server:**
   ```bash
   npm run dev
   ```

4. **Build for production:**
   ```bash
   npm run build
   ```

## API Endpoints

### Get Status
```
GET /api/status
```
Returns the current water and coffee levels, along with container capacities.

### Make Coffee
```
POST /api/make/espresso
POST /api/make/double-espresso
POST /api/make/americano
```
Makes the specified type of coffee. Returns success message and remaining resources.

### Fill Containers
```
POST /api/fill/water
POST /api/fill/coffee
```
Body:
```json
{
  "amount": 500
}
```
Fills the specified container with the given amount (ml for water, g for coffee).

## Coffee Machine Specifications

- **Water Container**: 2000ml capacity (configurable)
- **Coffee Container**: 500g capacity (configurable)
- **Espresso**: 8g coffee, 24ml water
- **Double Espresso**: 16g coffee, 48ml water
- **Americano**: 16g coffee, 148ml water

## Storage Backends

The application supports multiple storage backends:

1. **File Storage** (default): Persists state to `coffee_machine_state.json`
2. **In-Memory Storage**: State is lost on restart (useful for testing)

To switch storage backends, modify the `StorageManager` initialization in `backend/app/main.py`:

```python
# For file storage (default)
storage_manager = StorageManager(storage_type="file")

# For in-memory storage
storage_manager = StorageManager(storage_type="memory")
```

## Testing

### Backend Tests

Run all tests:
```bash
cd backend
pytest
```

Run with coverage:
```bash
pytest --cov=app
```

### Test Coverage

The test suite includes:
- Coffee machine business logic tests
- Storage backend tests (in-memory and file-based)
- API endpoint tests
- Error handling tests

## Postman Collection

Import `postman_collection.json` into Postman to test all API endpoints. The collection includes:
- Get Status
- Make Espresso
- Make Double Espresso
- Make Americano
- Fill Water
- Fill Coffee

## Assumptions Made

1. **State Persistence**: The default storage uses a JSON file (`coffee_machine_state.json`). The file is created automatically if it doesn't exist.

2. **Container Sizes**: While the specification mentions that other container sizes can be attached, the current implementation uses fixed standard sizes (2000ml water, 500g coffee). The architecture supports easy extension to make these configurable.

3. **Ristretto**: The specification mentions ristretto (8g coffee, 16ml water), but it's not listed as a required endpoint. It's not implemented in the API, but the architecture makes it easy to add.

4. **Error Messages**: All error messages are human-readable and descriptive, explaining what went wrong and what values are needed.

5. **API Design**: RESTful API design with clear endpoint naming conventions.

6. **CORS**: The frontend is configured to connect to `localhost:8000` by default. CORS is enabled for common development ports.

7. **Docker Networking**: In Docker Compose, services can communicate using service names. The frontend uses `localhost:8000` for API calls, which works when accessing from the host machine.

## Future Enhancements

Potential improvements that could be added:
- Database storage backend (PostgreSQL, SQLite)
- Redis storage backend for distributed systems
- Authentication and user management
- Coffee history/statistics
- Multiple machine support
- WebSocket support for real-time updates
- Container size configuration via API
- Ristretto endpoint

## Troubleshooting

### Backend won't start
- Ensure port 8000 is not already in use
- Check that all dependencies are installed
- Verify Python version is 3.11+

### Frontend won't connect to backend
- Ensure backend is running on port 8000
- Check CORS settings in `backend/app/main.py`
- Verify `VITE_API_URL` environment variable if using custom URL

### State not persisting
- Check file permissions for `coffee_machine_state.json`
- Verify storage type is set to "file" (not "memory")
- Ensure the file path is writable

## License

This project is created for assessment purposes.

## Author

Created as part of a coding challenge assessment.

