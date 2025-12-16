# FNOL Agent - Project Structure & Architecture

## Directory Structure

```
fnol-agent/
├── app.py                          # Flask web application
├── start_app.py                    # Setup and startup script
├── run.bat                         # Windows startup script
├── run.sh                          # Linux/macOS startup script
├── requirements.txt                # Python dependencies
├── README.md                       # Main documentation
├── WEB_UI_GUIDE.md                # Web UI user guide
├── PROJECT_STRUCTURE.md           # This file
│
├── src/
│   ├── extractor.py               # Field extraction engine
│   ├── router.py                  # Routing decision engine
│   └── agent.py                   # CLI agent orchestrator
│
├── templates/
│   └── index.html                 # Web UI template
│
├── static/
│   ├── css/
│   │   └── style.css              # UI styling
│   └── js/
│       └── main.js                # UI interactions & API calls
│
├── documents/                      # Sample FNOL documents
│   ├── fnol_001.txt
│   ├── fnol_002.txt
│   ├── fnol_003.txt
│   ├── fnol_004.txt
│   └── fnol_005.txt
│
├── uploads/                        # Temporary upload directory
│   └── (auto-created)
│
└── output/                         # Processing results
    └── fnol_processing_results.json
```

## File Descriptions

### Core Application Files

#### `app.py` - Flask Web Application
- Main web server implementation
- REST API endpoints
- File upload handling
- Document processing orchestration
- **Key Functions**:
  - `upload_file()` - Single file upload
  - `process_batch()` - Batch file processing
  - `get_sample_documents()` - List available samples
  - `process_sample()` - Process sample document

#### `start_app.py` - Setup & Startup Script
- Checks for required dependencies
- Installs missing packages
- Starts the Flask application
- Provides user-friendly error messages

#### `run.bat` - Windows Launcher
- Windows batch file for starting the app
- Checks Python installation
- Installs dependencies if needed
- Launches the web server

#### `run.sh` - Unix/Linux/macOS Launcher
- Shell script for starting the app
- Checks Python 3 installation
- Installs dependencies if needed
- Launches the web server

### Processing Engines (src/)

#### `extractor.py` - Field Extraction Engine
- Pattern-based field extraction
- Regex-based parsing
- Data type conversion
- **Classes**:
  - `PolicyInfo` - Policy data holder
  - `IncidentInfo` - Incident data holder
  - `InvolvedParties` - Parties data holder
  - `AssetDetails` - Asset data holder
  - `ClaimInfo` - Claim data holder
  - `FNOLExtractor` - Main extraction engine

#### `router.py` - Routing Decision Engine
- Implements routing rules
- Fraud detection
- Missing field identification
- **Classes**:
  - `RoutingEngine` - Decision logic
- **Key Methods**:
  - `route_claim()` - Main routing logic
  - `_apply_routing_rules()` - Rule application
  - `_analyze_fraud_indicators()` - Fraud scoring

#### `agent.py` - CLI Agent Orchestrator
- Command-line interface
- Batch processing
- Result aggregation
- Report generation

### Web Interface (templates/)

#### `index.html` - Main UI Template
- Single document tab
- Batch processing tab
- Sample documents tab
- Results display section
- **Key Sections**:
  - Upload areas
  - File info display
  - Processing indicators
  - Results panels
  - Export buttons

### Styling & Interaction (static/)

#### `css/style.css` - UI Stylesheet
- Responsive design
- Dark/light components
- Badge styling
- Form styling
- **Key Styles**:
  - Color scheme (blue primary)
  - Grid layouts
  - Animations
  - Media queries

#### `js/main.js` - Frontend JavaScript
- Tab navigation
- File upload handling
- API communication
- Results rendering
- JSON export functionality
- **Key Functions**:
  - `setupTabNavigation()` - Tab switching
  - `uploadSingleFile()` - Single file upload
  - `uploadBatchFiles()` - Batch upload
  - `displaySingleResult()` - Result rendering
  - `displayBatchResults()` - Batch result rendering

### Sample Documents (documents/)

Five sample FNOL documents demonstrating different claim types and routing scenarios:

- **fnol_001.txt** - Vehicle collision (Fast-Track)
- **fnol_002.txt** - Water damage (Standard Processing)
- **fnol_003.txt** - Work injury (Specialist Queue)
- **fnol_004.txt** - Theft incomplete (Manual Review)
- **fnol_005.txt** - Fraud case (Investigation Queue)

### Configuration Files

#### `requirements.txt`
Python package dependencies:
- Flask 2.3.2 - Web framework
- Werkzeug 2.3.6 - WSGI utilities

## Architecture Overview

### Request Flow

```
User Browser
    ↓
Web Interface (HTML/CSS/JS)
    ↓
Flask App (app.py)
    ↓
File Upload Handler
    ↓
FNOLExtractor → Regex Patterns → Extracted Fields
    ↓
RoutingEngine → Rules Application → Routing Decision
    ↓
JSON Response
    ↓
Results Display (Browser)
    ↓
Export (JSON/CSV)
```

### Data Flow

```
Input Document (TXT/PDF/DOC)
    ↓
Read & Parse
    ↓
Extract Fields using Regex
    ↓
Validate Mandatory Fields
    ↓
Analyze for Fraud Indicators
    ↓
Calculate Damage Amount
    ↓
Apply Routing Rules
    ↓
Generate Output JSON
    ↓
Display Results / Export
```

### Processing Pipeline

1. **File Upload** - Receive document from user
2. **Text Extraction** - Read and normalize text
3. **Field Extraction** - Parse using regex patterns
4. **Validation** - Check mandatory fields
5. **Fraud Analysis** - Score for suspicious indicators
6. **Routing Decision** - Apply business rules
7. **JSON Generation** - Format results
8. **Display/Export** - Show to user or download

## API Endpoints

### Public Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Main web interface |
| POST | `/api/upload` | Upload single document |
| POST | `/api/process-batch` | Batch processing |
| GET | `/api/sample-documents` | List samples |
| GET | `/api/process-sample/<name>` | Process sample |

### Request/Response Format

**Upload Endpoint:**
```json
POST /api/upload
Content-Type: multipart/form-data

Response:
{
  "documentFile": "claim.txt",
  "extractedFields": {...},
  "missingFields": [...],
  "flags": [...],
  "recommendedRoute": "Fast-Track Processing",
  "reasoning": "..."
}
```

**Batch Endpoint:**
```json
POST /api/process-batch
Content-Type: multipart/form-data

Response:
{
  "totalProcessed": 5,
  "results": [...],
  "summary": {
    "totalClaims": 5,
    "byRoute": {...},
    "allFlags": [...],
    "averageDamage": 18200
  }
}
```

## Technology Stack

### Backend
- **Language**: Python 3.7+
- **Framework**: Flask 2.3.2
- **WSGI**: Werkzeug 2.3.6
- **Processing**: Standard library (regex, json, pathlib)

### Frontend
- **Markup**: HTML5
- **Styling**: CSS3 with flexbox/grid
- **Interaction**: Vanilla JavaScript (ES6+)
- **API**: Fetch API for async communication

### Deployment
- **Development**: Flask development server
- **Production**: Can use Gunicorn/Waitress
- **Containers**: Docker-ready

## Extending the System

### Adding New Field Extraction

Edit `src/extractor.py`:
```python
def _extract_custom_field(self, text: str):
    pattern = r'Custom Field[:\s]+([^\n]+)'
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        self.extracted_value = match.group(1).strip()
```

### Adding New Routing Rules

Edit `src/router.py`:
```python
def _apply_routing_rules(self, ...):
    # Add new rule
    if some_condition:
        self.routing_decision = "New Route"
        self.reasoning.append("Reason for new route")
        self.flags.append("NEW_FLAG")
        return
```

### Adding New UI Features

Edit `templates/index.html` and `static/js/main.js`:
1. Add HTML elements
2. Add event listeners in JavaScript
3. Add styling in CSS
4. Connect to API

### Supporting Additional File Formats

1. Add PDF support: Use `pdfplumber` or `PyPDF2`
2. Add OCR support: Use `pytesseract` or `EasyOCR`
3. Update `allowed_file()` function
4. Update UI validation

## Configuration

### File Size Limit
`app.py` line 20:
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
```

### Flask Debug Mode
`app.py` line 119:
```python
app.run(debug=True, ...)  # Set to False in production
```

### Server Address & Port
`app.py` line 119:
```python
app.run(..., host='0.0.0.0', port=5000)
```

## Performance Considerations

- **Processing Time**: ~100ms per document (typical)
- **Memory**: ~50MB for typical operations
- **Concurrency**: Single-threaded (Flask development)
- **Batch Size**: Optimal 10-20 documents per batch

## Security Considerations

- **File Upload**: Size limit (16MB) and extension validation
- **Path Traversal**: Using `secure_filename()`
- **Input Validation**: Regex patterns and type checking
- **CORS**: Open for local development, should be restricted in production
- **HTTPS**: Required for production deployment

## Testing

### Manual Testing
1. Use sample documents to verify functionality
2. Test edge cases with custom documents
3. Verify export functionality
4. Test batch processing with various sizes

### Automated Testing (Optional Enhancement)
Create `tests/test_extractor.py`:
```python
def test_policy_extraction():
    extractor = FNOLExtractor()
    result = extractor.extract_policy_info(sample_text)
    assert result['policy_number'] == 'POL-2024-456789'
```

## Maintenance

### Regular Tasks
- Monitor server logs
- Backup processing results
- Update sample documents
- Keep dependencies current

### Troubleshooting
- Check server console for errors
- Review browser console for JavaScript errors
- Verify file permissions
- Check disk space for uploads

## Deployment Checklist

- [ ] Set Flask debug=False
- [ ] Use production WSGI server (Gunicorn/Waitress)
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Set up logging
- [ ] Configure file upload directory
- [ ] Set appropriate file size limits
- [ ] Regular backups
- [ ] Monitor performance
- [ ] Security audit

## Future Enhancements

1. **PDF Support** - Direct PDF text extraction with OCR
2. **Database** - Store processing history
3. **Authentication** - User login and access control
4. **Scheduling** - Batch processing scheduler
5. **Notifications** - Email alerts for investigation flags
6. **Analytics** - Dashboard with processing statistics
7. **Machine Learning** - Improved fraud detection
8. **Multi-language** - Support for multiple languages
9. **API Documentation** - Swagger/OpenAPI spec
10. **Docker** - Containerized deployment

---

**Document Version**: 1.0  
**Last Updated**: December 2025  
**Maintained By**: Insurance Automation Team
