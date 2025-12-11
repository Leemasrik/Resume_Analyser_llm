import sys
import io
# Mocking parts of the app to test logic without full Flask/Request context for now
from unittest.mock import MagicMock, patch

# Mock pypdf and resume parser BEFORE importing app 
# (though app imports resume_parser, we can patch the function in app)
with patch('resume_parser.extract_text_from_pdf', return_value="Skills: Python, Java, SQL, React"):
    import app
    
    # Mock request
    with app.app.test_request_context('/analyze', method='POST', data={'job': 'Looking for Python and SQL developer'}):
        # Mock file storage
        file_mock = MagicMock()
        file_mock.save.return_value = None
        
        with patch('flask.request') as request_mock:
            request_mock.files = {'resume': file_mock}
            request_mock.form = {'job': 'Looking for Python and SQL developer'}
            
            print(">>> STARTING ANALYSIS TEST...")
            try:
                # We need to ensure we don't actually delete a file that doesn't exist
                with patch('os.remove'):
                    # Call the function directly
                    response = app.analyze_resume()
                    print(">>> RESPONSE RECEIVED")
                    print(response.get_json())
            except Exception as e:
                print(f">>> ERROR: {e}")
