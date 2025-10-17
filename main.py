import os
import logging
import sys
from flask import Flask, request, jsonify, Response, send_from_directory
from flask_cors import CORS
from datetime import datetime

try:
    from parser import Parser
    from generator import Generator
    from utils import Utils
    import globals
except ImportError as e:
    logging.error(f"Import error: {e}")
    # Fallback: try direct import
    try:
        from parser import Parser
        from generator import Generator
        from utils import Utils
        import globals
    except ImportError as e2:
        logging.error(f"Fallback import also failed: {e2}")
        raise

app = Flask(__name__)
CORS(app)

# Configure logging system
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/simulix.log'),  # Log to file
        logging.StreamHandler()  # Log to console
    ]
)
logger = logging.getLogger(__name__)

# Create directories for logs and outputs if they don't exist
os.makedirs('logs', exist_ok=True)
os.makedirs('outputs', exist_ok=True)

@app.route('/')
def home():
    """Serves the main page"""
    try:
        with open('static/index.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return jsonify({
            'status': 'running',
            'service': 'SimuliX Code Processor',
            'timestamp': datetime.now().isoformat(),
            'note': 'Frontend is not available - API only'
        })

# Serve static files
@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serves static files"""
    try:
        static_dir = os.path.join(app.root_path, 'static')
        return send_from_directory(static_dir, filename)
    except Exception as e:
        return jsonify({'error': f'File {filename} not found'}), 404

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/run-code', methods=['POST'])
def run_code():
    try:
        logger.info("Processing new request for code execution")

        # Get JSON data from request
        data = request.json
        if not data:
            return jsonify({'error': 'No data sent'}), 400

        # Extract files from request
        globals.files = data.get('files', {})

        if not globals.files:
            return jsonify({'error': 'No files found for processing'}), 400

        logger.info(f"Processing {len(globals.files)} files")

        result = "Files received:\n\n"
        # Debug showing files received
        # for filename, content in globals.files.items():
        #     result += f"=== {filename} ===\n{content[:200]}{'...' if len(content) > 200 else ''}\n\n"

        result += f"Total: {len(globals.files)} files processed!\n\n"

        # Reset all global variables for fresh processing
        globals.opened_files.clear()
        globals.macro_definitions.clear()
        globals.currently_processing.clear()
        globals.vectors.clear()
        globals.equations.clear()
        globals.main_variables.clear()
        globals.all_variables.clear()
        globals.equations_coefficients.clear()
        globals.final_coefficients.clear()
        globals.other_diff_coeffs.clear()
        output_buffer = Utils.clear_captured_output()
        globals.spaces = 4

        # Start code processing
        Utils.reset_file()
        Utils.write_in_file("# include \"simulix.h\"")
        Utils.write_in_file("int main()")
        Utils.write_in_file("{")

        # logger.info("Starting to process main.smlx file") DEBUG
        Parser.read_file("main.smlx")
        Utils.write_in_file("}")
        print("PROCESARE COEFICIENTI")
        Generator.process_equation_coefficients()
        if "t" in globals.final_coefficients and globals.final_coefficients["t"]:
            # Print results for verification
            print("Main variables:", globals.main_variables)
            print("All differential types:", sorted(globals.all_variables))
            print("\nFinal coefficients:")
            for var, coefs in globals.final_coefficients.items():
                print(f"  {var}: {coefs}")
            print("\nOther diff coeffs:", globals.other_diff_coeffs)
            Generator.floatA()
            Generator.floatB()
            Generator.floatgradA()
            Generator.floatgradB()
            Generator.floathessA()
            Generator.floathessB()

        # Read the generated output file
        output_file_path = "/app/outputs/output.txt"
        combined_output = result

        try:
            if os.path.exists(output_file_path):
                with open(output_file_path, 'r', encoding='utf-8') as f:
                    real_output = f.read()
                    combined_output += "=== Content of output.txt ===\n" + real_output
            else:
                combined_output += f"[Info] The output.txt file has not been generated yet."
        except Exception as e:
            logger.error(f"Error reading output.txt: {str(e)}")
            combined_output += f"[Error] Could not read output.txt: {str(e)}"

        logger.info("Processing completed successfully")
        return Response(combined_output, mimetype='text/plain; charset=utf-8')

    except Exception as e:
        logger.error(f"Error in code processing: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Get port from environment variable, default to 5000
    port = int(os.environ.get('PORT', 5000))
    # Get debug mode from environment variable
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

    logger.info(f"Starting SimuliX server on port {port}")
    # Run the Flask app
    app.run(host='0.0.0.0', port=port, debug=debug)