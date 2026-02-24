from flask import Flask, request, jsonify
from flask_restful import Api, Resource
from flask_cors import CORS  # Add this line

# Initialize the Flask application
app = Flask(__name__)
CORS(app)  # Add this line to enable CORS
api = Api(app)

# Sample data storage (in real app, you'd use a database)
tasks = [
    {
        'id': 1,
        'title': 'Learn REST API',
        'description': 'Build my first REST API',
        'done': False
    },
    {
        'id': 2,
        'title': 'Learn WebSockets',
        'description': 'Add real-time features',
        'done': False
    }
]

# Helper function to find a task by ID
def find_task(task_id):
    return next((task for task in tasks if task['id'] == task_id), None)

# Task Resource for individual task operations
class TaskResource(Resource):
    def get(self, task_id):
        """GET /tasks/<id> - Retrieve a specific task"""
        task = find_task(task_id)
        if task:
            return task, 200
        return {'message': 'Task not found'}, 404
    
    def put(self, task_id):
        """PUT /tasks/<id> - Update a specific task"""
        task = find_task(task_id)
        if not task:
            return {'message': 'Task not found'}, 404
        
        data = request.get_json()
        task.update(data)
        return task, 200
    
    def delete(self, task_id):
        """DELETE /tasks/<id> - Delete a specific task"""
        task = find_task(task_id)
        if not task:
            return {'message': 'Task not found'}, 404
        
        tasks.remove(task)
        return {'message': 'Task deleted'}, 200

# Task List Resource for collection operations
class TaskListResource(Resource):
    def get(self):
        """GET /tasks - Retrieve all tasks"""
        return tasks, 200
    
    def post(self):
        """POST /tasks - Create a new task"""
        data = request.get_json()
        
        # Validate required fields
        if not data or 'title' not in data:
            return {'message': 'Title is required'}, 400
        
        # Create new task
        new_task = {
            'id': len(tasks) + 1,
            'title': data['title'],
            'description': data.get('description', ''),
            'done': data.get('done', False)
        }
        
        tasks.append(new_task)
        return new_task, 201

# Register the resources with their URLs
api.add_resource(TaskListResource, '/tasks')
api.add_resource(TaskResource, '/tasks/<int:task_id>')

if __name__ == '__main__':
    print("\n🚀 REST API Server Starting...")
    print("📝 Available endpoints:")
    print("   GET    /tasks        - List all tasks")
    print("   POST   /tasks        - Create new task")
    print("   GET    /tasks/[id]   - Get specific task")
    print("   PUT    /tasks/[id]   - Update task")
    print("   DELETE /tasks/[id]   - Delete task")
    print("\n📡 Server running at: http://127.0.0.1:5000\n")
    app.run(debug=True)

