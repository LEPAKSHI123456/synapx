"""
FNOL Agent Web Application
Flask-based web interface for FNOL document processing
Integrated with Microsoft Azure Foundry API
"""

import json
import os
from pathlib import Path
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, jsonify, send_file
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from extractor import FNOLExtractor
from router import RoutingEngine
from azure_foundry import AzureFoundryClient

# Initialize Flask app
app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

# Initialize processing components
extractor = FNOLExtractor()
router = RoutingEngine()

# Initialize Azure Foundry client (optional - only if credentials are available)
azure_client = None
try:
    azure_client = AzureFoundryClient()
    print("✓ Azure Foundry API client initialized successfully")
except ValueError as e:
    print(f"⚠ Azure Foundry API not configured: {e}")
except Exception as e:
    print(f"⚠ Failed to initialize Azure Foundry client: {e}")


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def process_fnol_document(file_path):
    """Process a single FNOL document"""
    try:
        # Read document with encoding fallback
        document_text = None
        encodings = ['utf-8', 'utf-8-sig', 'cp1252', 'iso-8859-1', 'ascii']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    document_text = f.read()
                break
            except (UnicodeDecodeError, LookupError):
                continue
        
        if document_text is None:
            # Last resort: read as binary and decode with error handling
            with open(file_path, 'rb') as f:
                document_text = f.read().decode('utf-8', errors='replace')
    except Exception as e:
        return {
            'error': f'Failed to read document: {str(e)}',
            'file': file_path
        }

    # Extract fields
    extracted_fields = extractor.extract_all_fields(document_text)

    # Identify missing mandatory fields
    missing_fields = get_missing_fields(extracted_fields)

    # Route claim
    recommended_route, reasoning, flags = router.route_claim(extracted_fields, document_text)

    # Compile result
    result = {
        'documentFile': Path(file_path).name,
        'extractedFields': extracted_fields,
        'missingFields': missing_fields,
        'flags': flags,
        'recommendedRoute': recommended_route,
        'reasoning': reasoning,
    }

    return result


def get_missing_fields(extracted_fields):
    """Get list of missing fields from extraction result"""
    missing = []

    required_sections = {
        'policyInformation': [
            'policy_number',
            'policyholder_name',
            'effective_date',
        ],
        'incidentInformation': [
            'incident_date',
            'location',
            'description',
        ],
        'claimInformation': ['claim_type', 'initial_estimate'],
        'assetDetails': ['asset_type'],
        'involvedParties': ['claimant'],
    }

    for section, required_fields in required_sections.items():
        section_data = extracted_fields.get(section, {})
        for field in required_fields:
            if field not in section_data or section_data[field] is None:
                readable = field.replace('_', ' ').title()
                section_name = (section
                                .replace('policyInformation', 'Policy')
                                .replace('incidentInformation', 'Incident')
                                .replace('claimInformation', 'Claim')
                                .replace('assetDetails', 'Asset')
                                .replace('involvedParties', 'Parties'))
                missing.append(f'{section_name}: {readable}')

    return list(set(missing))


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing"""
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']

        # Check if file is empty
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        # Check if file is allowed
        if not allowed_file(file.filename):
            return jsonify({
                'error': f'File type not allowed. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400

        # Save file
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        # Process document
        result = process_fnol_document(file_path)

        # Clean up uploaded file
        try:
            os.remove(file_path)
        except:
            pass

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': f'Processing failed: {str(e)}'}), 500


@app.route('/api/process-batch', methods=['POST'])
def process_batch():
    """Handle batch file upload and processing"""
    try:
        # Check if files are in request
        if 'files' not in request.files:
            return jsonify({'error': 'No files provided'}), 400

        files = request.files.getlist('files')

        if not files:
            return jsonify({'error': 'No files selected'}), 400

        results = []
        
        for file in files:
            if file and allowed_file(file.filename):
                # Save file
                filename = secure_filename(file.filename)
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)

                # Process document
                result = process_fnol_document(file_path)
                results.append(result)

                # Clean up uploaded file
                try:
                    os.remove(file_path)
                except:
                    pass

        if not results:
            return jsonify({'error': 'No valid files to process'}), 400

        return jsonify({
            'totalProcessed': len(results),
            'results': results,
            'summary': generate_summary(results)
        }), 200

    except Exception as e:
        return jsonify({'error': f'Batch processing failed: {str(e)}'}), 500


def generate_summary(results):
    """Generate summary of processing results"""
    summary = {
        'totalClaims': len(results),
        'byRoute': {},
        'allFlags': set(),
        'averageDamage': 0
    }

    total_damage = 0
    damage_count = 0

    for result in results:
        if 'error' not in result:
            # Count by route
            route = result.get('recommendedRoute', 'Unknown')
            summary['byRoute'][route] = summary['byRoute'].get(route, 0) + 1

            # Collect flags
            for flag in result.get('flags', []):
                summary['allFlags'].add(flag)

            # Calculate average damage
            damage = result.get('extractedFields', {}).get('assetDetails', {}).get('estimated_damage')
            if damage:
                total_damage += damage
                damage_count += 1

    if damage_count > 0:
        summary['averageDamage'] = total_damage / damage_count

    # Convert set to list for JSON serialization
    summary['allFlags'] = list(summary['allFlags'])

    return summary


@app.route('/api/sample-documents', methods=['GET'])
def get_sample_documents():
    """Get list of sample documents"""
    documents_dir = os.path.join(os.path.dirname(__file__), 'documents')
    samples = []

    if os.path.exists(documents_dir):
        for txt_file in sorted(Path(documents_dir).glob('*.txt')):
            samples.append({
                'name': txt_file.name,
                'path': str(txt_file)
            })

    return jsonify({'samples': samples}), 200


@app.route('/api/process-sample/<filename>', methods=['GET'])
def process_sample(filename):
    """Process a sample document"""
    try:
        documents_dir = os.path.join(os.path.dirname(__file__), 'documents')
        file_path = os.path.join(documents_dir, secure_filename(filename))

        if not os.path.exists(file_path):
            return jsonify({'error': 'Sample document not found'}), 404

        result = process_fnol_document(file_path)
        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': f'Processing failed: {str(e)}'}), 500


# ==================== Azure Foundry API Endpoints ====================

@app.route('/api/azure/health', methods=['GET'])
def azure_health():
    """Check Azure Foundry API connectivity"""
    if not azure_client:
        return jsonify({'error': 'Azure Foundry client not configured'}), 503
    
    result = azure_client.health_check()
    status_code = 200 if result['success'] else 503
    return jsonify(result), status_code


@app.route('/api/azure/submit', methods=['POST'])
def azure_submit_document():
    """Submit document to Azure Foundry for processing"""
    if not azure_client:
        return jsonify({'error': 'Azure Foundry client not configured'}), 503
    
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'error': f'File type not allowed. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Save and read file
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Read document content
        document_text = None
        encodings = ['utf-8', 'utf-8-sig', 'cp1252', 'iso-8859-1', 'ascii']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    document_text = f.read()
                break
            except (UnicodeDecodeError, LookupError):
                continue
        
        if document_text is None:
            with open(file_path, 'rb') as f:
                document_text = f.read().decode('utf-8', errors='replace')
        
        # Submit to Azure Foundry
        metadata = {
            'filename': filename,
            'source': 'FNOL Web UI'
        }
        
        azure_result = azure_client.submit_document(document_text, metadata)
        
        # Clean up uploaded file
        try:
            os.remove(file_path)
        except:
            pass
        
        status_code = 200 if azure_result['success'] else 500
        return jsonify(azure_result), status_code
    
    except Exception as e:
        return jsonify({'error': f'Submission failed: {str(e)}'}), 500


@app.route('/api/azure/status/<document_id>', methods=['GET'])
def azure_document_status(document_id):
    """Get processing status from Azure Foundry"""
    if not azure_client:
        return jsonify({'error': 'Azure Foundry client not configured'}), 503
    
    result = azure_client.get_processing_status(document_id)
    status_code = 200 if result['success'] else 500
    return jsonify(result), status_code


@app.route('/api/azure/result/<document_id>', methods=['GET'])
def azure_document_result(document_id):
    """Get processed result from Azure Foundry"""
    if not azure_client:
        return jsonify({'error': 'Azure Foundry client not configured'}), 503
    
    result = azure_client.get_document_result(document_id)
    status_code = 200 if result['success'] else 500
    return jsonify(result), status_code


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    return jsonify({'error': 'File is too large. Maximum size is 16MB.'}), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
