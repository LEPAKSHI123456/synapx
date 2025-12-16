# FNOL Agent Web UI - User Guide

## Getting Started

### System Requirements
- Python 3.7 or higher
- 100 MB free disk space
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation Steps

1. **Clone/Download the Project**
   ```
   C:\Users\YourUsername\fnol-agent\
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Web Application**
   
   **Windows:**
   ```batch
   run.bat
   ```
   
   **macOS/Linux:**
   ```bash
   ./run.sh
   ```

4. **Open in Browser**
   ```
   http://localhost:5000
   ```

## User Interface Walkthrough

### Header
- **Title**: FNOL Document Processing Agent
- **Description**: Automated First Notice of Loss Document Processing & Claim Routing

### Navigation Tabs

#### 1. Upload Document
Upload a single FNOL document for processing.

**Steps:**
1. Click on the upload area or drag-and-drop a file
2. Supported formats: TXT, PDF, DOC, DOCX
3. Click "Process Document" button
4. View results in the results section

**What You'll See:**
- Document name
- Recommended routing decision
- Color-coded route badge
- Detailed reasoning
- Any flags detected
- Missing mandatory fields
- All extracted fields
- Raw JSON output

#### 2. Batch Processing
Upload multiple documents at once for efficient processing.

**Steps:**
1. Click on the upload area or drag-and-drop multiple files
2. Review the file list
3. Click "Process Batch" button
4. View summary and individual results

**Batch Results Include:**
- Total claims processed
- Average damage amount
- Summary of claims by route
- All flags encountered
- Individual claim details
- Export options (JSON and CSV)

#### 3. Sample Documents
Test the system with pre-loaded sample FNOL documents.

**Available Samples:**
- `fnol_001.txt` - Simple vehicle collision (Fast-Track eligible)
- `fnol_002.txt` - High-value water damage (Standard Processing)
- `fnol_003.txt` - Work-related injury (Specialist Queue)
- `fnol_004.txt` - Incomplete theft claim (Manual Review)
- `fnol_005.txt` - Potential fraud case (Investigation Queue)

**To Process:**
1. Click on any sample card
2. Click "Process Sample" button
3. Results appear immediately

## Results Interpretation

### Routing Decisions

#### Fast-Track Processing (Green)
- **Criteria**: Estimated damage < $25,000
- **Processing**: Expedited review
- **Example**: Minor vehicle damage ($8,500)

#### Standard Processing (Blue)
- **Criteria**: Estimated damage ≥ $25,000, no fraud indicators
- **Processing**: Detailed review required
- **Example**: Water damage to residential property ($45,000)

#### Specialist Queue (Orange)
- **Criteria**: Claim type includes "injury"
- **Processing**: Requires specialist assessment
- **Example**: Workers compensation claim ($12,000)

#### Investigation Queue (Red)
- **Criteria**: Fraud indicators detected
- **Processing**: Special fraud investigation unit
- **Example**: Document contains "staged" or "inconsistent" language

#### Manual Review (Gray)
- **Criteria**: Missing mandatory fields
- **Processing**: Manual data collection and verification
- **Example**: Incomplete incident information

### Extracted Fields

**Policy Information**
- Policy Number: Unique identifier for the insurance policy
- Policyholder Name: Name of the insured
- Effective Date: Policy start date
- Expiration Date: Policy end date

**Incident Information**
- Incident Date: When the incident occurred
- Incident Time: Time of the incident
- Location: Where the incident occurred
- Description: Detailed description of what happened

**Involved Parties**
- Claimant: Person filing the claim
- Claimant Contact: Phone and email
- Third Party: Other parties involved
- Third Party Contact: Contact information

**Asset Details**
- Asset Type: Category (Vehicle, Property, Equipment, etc.)
- Asset ID: VIN, property address, serial number
- Estimated Damage: Dollar amount of damage
- Make/Model/Year: Details for vehicles

**Claim Information**
- Claim Type: Category (Property Damage, Bodily Injury, Theft, etc.)
- Report Date: When claim was reported
- Initial Estimate: Initial damage estimate
- Attachments: Supporting documents

### Flags Explained

| Flag | Meaning | Action |
|------|---------|--------|
| FAST_TRACK_ELIGIBLE | Low-value claim | Process quickly |
| HIGH_VALUE_CLAIM | High-value claim | Detailed review needed |
| SPECIALIST_REQUIRED | Injury claim | Route to specialist |
| FRAUD_SUSPECTED | Suspicious language | Investigate further |
| MISSING_MANDATORY_FIELDS | Incomplete information | Collect missing data |

### Missing Fields Alert

When the system identifies missing mandatory fields, it lists them for follow-up:
- Policy: Policy Number, Policyholder Name, Effective Date
- Incident: Date, Location, Description
- Claim: Type, Initial Estimate
- Parties: Claimant information
- Asset: Asset Type

## How to Use Results

### For Single Document Processing

1. **Review Routing Decision**: Check if claim is correctly routed
2. **Verify Extracted Data**: Confirm accuracy of extracted information
3. **Check Flags**: Note any special handling requirements
4. **Address Missing Fields**: Contact claimant if fields are incomplete
5. **Export Results**: Save JSON for integration with other systems

### For Batch Processing

1. **Review Summary**: Check distribution of claims by route
2. **Identify Issues**: Look for patterns in missing fields or flags
3. **Export Data**: Download results for analysis or integration
4. **Quality Check**: Verify a sample of results
5. **Proceed with Routing**: Send claims to appropriate queues

## Export Options

### JSON Export
- **Single Document**: Copy to clipboard or download individual JSON
- **Batch**: Download all results as single JSON file
- **Format**: Standard JSON with full claim details
- **Use**: Integration with other systems, archives, data analysis

### CSV Export
- **Batch Summary**: Download as CSV spreadsheet
- **Columns**: Document name, Claim Type, Route, Damage, Flags
- **Format**: Excel-compatible CSV
- **Use**: Spreadsheet analysis, reporting, trending

## Tips & Troubleshooting

### General Tips

1. **Document Format**: TXT files are fastest processed; PDFs may be slower
2. **File Size**: Keep individual files under 16MB
3. **Batch Processing**: Process 10-20 files at a time for best performance
4. **Sample First**: Try sample documents to understand the system
5. **Regular Backups**: Download JSON results regularly

### Common Issues

| Issue | Solution |
|-------|----------|
| "File type not allowed" | Use TXT, PDF, DOC, or DOCX format |
| "File is too large" | Reduce file size (max 16MB) |
| "Processing failed" | Check file integrity and format |
| "No sample documents found" | Ensure documents/ folder exists |
| "Missing fields" warning | Contact claimant for complete information |

### Performance Tips

1. **Single vs Batch**: Use batch for 5+ documents
2. **Document Size**: Smaller files process faster
3. **Browser**: Use Chrome or Firefox for best performance
4. **Network**: Process on local network for speed
5. **Refresh**: Reload page if interface becomes unresponsive

## Keyboard Shortcuts

- **Tab Navigation**: Use Tab to move between fields
- **File Upload**: Ctrl+click to open file dialog
- **Copy JSON**: Double-click JSON to select all, then Ctrl+C
- **Search**: Ctrl+F to find text in results

## Data Privacy & Security

- **Local Processing**: All documents processed locally, not sent to external servers
- **Temporary Storage**: Uploaded files automatically deleted after processing
- **No Data Logging**: Processing results not logged unless you save them
- **Secure Export**: Use HTTPS in production environments

## Keyboard Shortcuts for Power Users

| Shortcut | Action |
|----------|--------|
| Ctrl+U | Focus upload area |
| Ctrl+B | Switch to batch tab |
| Ctrl+S | Download batch results |
| Ctrl+J | Copy JSON output |
| Ctrl+? | Show this help |

## Advanced Usage

### API Integration

The web interface provides REST APIs for programmatic access:

```python
import requests

# Upload single document
with open('document.txt', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:5000/api/upload', files=files)
    result = response.json()

# Process batch
files_list = [('files', open(f, 'rb')) for f in ['doc1.txt', 'doc2.txt']]
response = requests.post('http://localhost:5000/api/process-batch', files=files_list)
batch_result = response.json()

# Get sample documents
response = requests.get('http://localhost:5000/api/sample-documents')
samples = response.json()
```

### Workflow Integration

1. **Extract Results**: Export JSON from web UI
2. **Parse Data**: Load JSON in your system
3. **Route Claims**: Use routing decision to direct to appropriate queue
4. **Flag Follow-up**: Create tasks for flagged claims
5. **Track Status**: Maintain claim ID in your system

## Support & Help

### Frequently Asked Questions

**Q: Can I process PDF files?**
A: Yes, TXT, PDF, DOC, and DOCX formats are supported.

**Q: How long does processing take?**
A: Typical documents process in under 1 second.

**Q: Can I process files offline?**
A: Yes, the application runs locally on your machine.

**Q: What's the maximum file size?**
A: Individual files must be under 16MB.

**Q: Can I integrate this with my system?**
A: Yes, use the REST APIs provided.

**Q: Are there any file format requirements?**
A: Documents should be standard insurance forms with clear field labels.

## Version History

- **v1.0** - Initial release with web UI
  - Single document processing
  - Batch processing
  - Sample documents
  - JSON/CSV export
  - REST API

## Contact & Support

For issues, suggestions, or support:
1. Check this guide for common solutions
2. Review sample documents for expected format
3. Check logs for detailed error information

---

**Document Version**: 1.0  
**Last Updated**: December 2025  
**Status**: Production Ready
