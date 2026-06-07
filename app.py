import os
import sys

# Add the road_accident_detection directory to sys.path to resolve internal imports
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'road_accident_detection'))

# Import the Flask app instance from the road_accident_detection module
from app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
