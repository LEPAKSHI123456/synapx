# FNOL Agent - Quick Reference Guide

## 🚀 Getting Started (60 seconds)

### Step 1: Open Command Prompt
```
Windows: Press Win+R, type cmd, press Enter
Mac/Linux: Open Terminal
```

### Step 2: Navigate to Project
```bash
cd C:\Users\mlepa\fnol-agent
```

### Step 3: Start Application
```bash
python start_app.py
```

### Step 4: Open Browser
```
Go to: http://localhost:5000
```

**That's it!** The web interface is now live.

---

## 📋 Main Screen Overview

```
┌─────────────────────────────────────────────────────────┐
│         FNOL Document Processing Agent                  │
│   Automated First Notice of Loss Processing             │
└─────────────────────────────────────────────────────────┘

┌─ [Upload Document] [Batch Processing] [Sample Docs] ────┐
│                                                           │
│  Upload FNOL Document                                   │
│  ┌──────────────────────────────────────────────────┐   │
│  │                                                  │   │
│  │  📄 Drag and drop your file here                │   │
│  │     or                                           │   │
│  │  [Browse files]                                 │   │
│  │                                                  │   │
│  └──────────────────────────────────────────────────┘   │
│                                                           │
│  Selected file: document.txt                            │
│  [Process Document] [Clear]                            │
│                                                           │
└───────────────────────────────────────────────────────────┘
```

---

## 📁 Tab Guide

### Tab 1: Upload Document
**For:** Processing a single FNOL document
**Steps:**
1. Drag file into upload area OR click Browse
2. Select TXT, PDF, DOC, or DOCX file
3. Click "Process Document"
4. Wait for results (~1 second)
5. Review extracted data
6. Download JSON if needed

**File Types Supported:**
- ✅ .txt (Plain text) - Fastest
- ✅ .pdf (PDF documents)
- ✅ .doc, .docx (Microsoft Word)

**Maximum File Size:** 16 MB

---

### Tab 2: Batch Processing
**For:** Processing multiple documents at once
**Steps:**
1. Drag multiple files OR click Browse
2. Select multiple files (Ctrl+Click)
3. Review file list
4. Click "Process Batch"
5. Wait for all to process
6. View summary statistics
7. Download results (JSON or CSV)

**Batch Summary Shows:**
- Total claims processed
- Average damage amount
- Claims by routing type
- Flags encountered
- Individual details

**Export Options:**
- 📄 JSON - Full detailed results
- 📊 CSV - Summary spreadsheet

---

### Tab 3: Sample Documents
**For:** Testing and demonstration
**Available Samples:**
1. **fnol_001.txt** - Vehicle Collision
   - Amount: $8,500
   - Route: Fast-Track ✅
   
2. **fnol_002.txt** - Water Damage
   - Amount: $45,000
   - Route: Standard Processing
   
3. **fnol_003.txt** - Work Injury
   - Amount: $12,000
   - Route: Specialist Queue
   
4. **fnol_004.txt** - Theft (Incomplete)
   - Amount: $22,000
   - Route: Manual Review ⚠️
   
5. **fnol_005.txt** - Suspected Fraud
   - Amount: $3,500
   - Route: Investigation Queue 🚨

**To Process:**
- Click any sample card
- Click [Process Sample]
- Results appear instantly

---

## 📊 Results Interpretation

### Routing Badges Explained

| Badge | Meaning | Action Required |
|-------|---------|-----------------|
| 🟢 Fast-Track | Low damage < $25k | Expedited review |
| 🔵 Standard | High damage ≥ $25k | Detailed review |
| 🟠 Specialist | Injury claim | Medical assessment |
| 🔴 Investigation | Fraud suspected | Fraud investigation |
| ⚪ Manual Review | Missing fields | Data collection |

### Extracted Fields Categories

**Policy Information**
```
Policy Number:      POL-2024-456789
Policyholder:       John Smith
Effective Date:     01/15/2024
Expiration Date:    01/15/2025
```

**Incident Information**
```
Date:               12/10/2024
Time:               14:30
Location:           123 Oak Street, Springfield, IL
Description:        Vehicle collision at intersection...
```

**Involved Parties**
```
Claimant:           John Smith
Contact:            (555) 123-4567
Third Party:        Unknown (Hit and run)
```

**Asset Details**
```
Type:               Motor Vehicle
ID:                 VIN-2019-TOYOTA-RAV4
Damage Amount:      $8,500
Make/Model/Year:    2019 Toyota RAV4
```

**Claim Information**
```
Type:               Property Damage
Report Date:        12/11/2024
Initial Estimate:   $8,500
Attachments:        Police report, Photos (4)
```

---

## 🚩 Flags Guide

| Flag | Meaning |
|------|---------|
| FAST_TRACK_ELIGIBLE | Qualifies for quick processing |
| HIGH_VALUE_CLAIM | Requires detailed review |
| SPECIALIST_REQUIRED | Needs expert assessment |
| FRAUD_SUSPECTED | Fraud investigation needed |
| MISSING_MANDATORY_FIELDS | Incomplete - need more info |

---

## 💾 Export Options

### Download JSON
- **What:** Complete claim data in structured format
- **When:** Need detailed information for integration
- **Size:** Typically 5-50 KB per claim
- **Format:** Standard JSON
- **Use:** System integration, data analysis, archives

### Download CSV
- **What:** Summary table of all claims
- **When:** Need overview for spreadsheet analysis
- **Columns:** File name, Type, Route, Damage, Flags
- **Format:** Excel-compatible CSV
- **Use:** Reporting, trending, quick review

### Copy to Clipboard
- **Action:** Copy JSON data to clipboard
- **Use:** Paste into another application
- **Keyboard:** Usually Ctrl+C or click button

---

## ⚙️ Common Tasks

### Task: Process a New FNOL Document
1. Go to "Upload Document" tab
2. Drag file or click browse
3. Select your FNOL document
4. Click "Process Document"
5. Review results
6. Download JSON if needed

**Time:** ~5 minutes

---

### Task: Process Multiple Claims
1. Go to "Batch Processing" tab
2. Select 5-20 FNOL documents
3. Click "Process Batch"
4. View summary statistics
5. Review individual results
6. Export JSON or CSV

**Time:** Depends on files, usually <1 min for 10 files

---

### Task: Integrate with Your System
1. Review JSON output format
2. Extract routing decision
3. Map to your queues:
   - Fast-Track → Quick review queue
   - Standard → Normal queue
   - Specialist → Specialist queue
   - Investigation → Fraud team
   - Manual Review → Data entry team
4. Send claim to appropriate queue
5. Maintain claim ID for tracking

---

### Task: Find Missing Information
1. Look for "Missing Fields" section
2. Contact claimant for missing data:
   - Policy information
   - Complete incident details
   - All party contact information
3. Re-upload document after obtaining info
4. Re-process to get complete extraction

---

## 🎯 Routing Decision Guide

**How Decisions Are Made:**

```
Step 1: Check for MISSING MANDATORY FIELDS
  ├─ YES → MANUAL REVIEW (collect missing data)
  └─ NO → Continue

Step 2: Check for FRAUD INDICATORS
  ├─ YES → INVESTIGATION QUEUE (fraud analysis)
  └─ NO → Continue

Step 3: Check CLAIM TYPE
  ├─ INJURY → SPECIALIST QUEUE (medical review)
  └─ NO → Continue

Step 4: Check DAMAGE AMOUNT
  ├─ < $25,000 → FAST-TRACK (quick processing)
  └─ ≥ $25,000 → STANDARD (detailed review)
```

---

## 🔍 Fraud Indicators Detected

The system flags documents containing:
- "fraud" or "suspected fraud"
- "staged" or "staged incident"
- "inconsistent" or "inconsistent timeline"
- "suspicious" or "suspicious claim"
- "collusion" or "conspiracy"
- "intentional" or "deliberate" damage

**Action:** If fraud suspected, refer to investigation team

---

## 📞 Support & Help

### Frequently Asked Questions

**Q: What file formats work?**
A: TXT (best), PDF, DOC, DOCX

**Q: How long does processing take?**
A: Usually under 1 second per document

**Q: Can I use this offline?**
A: Yes, application runs locally

**Q: What's the maximum file size?**
A: 16 MB per file

**Q: How do I integrate results?**
A: Use JSON export with your system

**Q: Are results saved?**
A: Only if you download them

**Q: Can I process the same file twice?**
A: Yes, re-upload and reprocess

**Q: What if extraction is wrong?**
A: Check document format, may need manual correction

---

## 🛠️ Troubleshooting

**Problem:** Browser won't connect
- **Solution:** 
  1. Verify app is running (check console)
  2. Use http://localhost:5000 (not https)
  3. Try different browser

**Problem:** File upload fails
- **Solution:**
  1. Check file size < 16MB
  2. Verify file format is TXT/PDF/DOC/DOCX
  3. Try a sample document first

**Problem:** Results look wrong
- **Solution:**
  1. Verify document format matches FNOL
  2. Check field labels in document
  3. Review extracted data carefully
  4. May need manual correction

**Problem:** Can't download results
- **Solution:**
  1. Check browser download settings
  2. Try right-click → Save As
  3. Check file browser for downloads

---

## 💡 Pro Tips

1. **Use Samples First** - Process sample docs to understand output format
2. **Batch Processing** - Process 5-20 files together for efficiency
3. **Export Regularly** - Download JSON for integration with your system
4. **Check Missing Fields** - Follow up on incomplete claims immediately
5. **Review Flags** - Investigate any fraud-flagged claims
6. **Document Format** - Use consistent FNOL document template
7. **Test Integration** - Test API with one document before full batch

---

## 📋 Document Checklist

For best extraction results, FNOL document should include:

### Policy Section
- ✅ Policy Number
- ✅ Policyholder Name
- ✅ Effective and Expiration Dates

### Incident Section
- ✅ Incident Date and Time
- ✅ Location (full address)
- ✅ Detailed Description

### Parties Section
- ✅ Claimant Name and Contact
- ✅ Third Party Info (if applicable)

### Asset Section
- ✅ Asset Type
- ✅ Asset ID/VIN/Address
- ✅ Damage Estimate

### Claim Section
- ✅ Claim Type
- ✅ Initial Estimate
- ✅ Attachments Listed

---

## 🎓 Learning Path

### Day 1: Explore
1. Open web interface
2. Process all 5 sample documents
3. Review different routing types
4. Understand extracted fields

### Day 2: Practice
1. Upload your own FNOL documents
2. Verify extraction accuracy
3. Test batch processing
4. Download and review JSON

### Day 3: Integrate
1. Review API documentation
2. Plan integration with your system
3. Create test cases
4. Deploy in production

---

## 📞 Quick Reference

| Need | Location |
|------|----------|
| How to use? | WEB_UI_GUIDE.md |
| Technical details? | PROJECT_STRUCTURE.md |
| Project info? | README.md |
| This quick guide? | QUICK_REFERENCE.md |
| Setup help? | SETUP_COMPLETE.md |

---

## 🎉 You're Ready!

Your FNOL Document Processing Agent is ready to use. 

**Start now:**
```bash
python start_app.py
```

**Then visit:**
```
http://localhost:5000
```

**Happy processing!** 🚀

---

*Version 1.0 | December 2025 | Production Ready*
