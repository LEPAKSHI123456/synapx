"""
FNOL Agent - Main Orchestrator
Coordinates extraction, validation, and routing for FNOL documents
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any

from extractor import FNOLExtractor
from router import RoutingEngine


class FNOLAgent:
    """Main FNOL processing agent"""

    def __init__(self):
        self.extractor = FNOLExtractor()
        self.router = RoutingEngine()

    def process_document(self, document_path: str) -> Dict[str, Any]:
        """
        Process a single FNOL document
        Returns JSON-formatted result with extracted fields, missing fields, routing decision
        """
        # Read document with encoding fallback
        try:
            document_text = None
            encodings = ['utf-8', 'utf-8-sig', 'cp1252', 'iso-8859-1', 'ascii']
            
            for encoding in encodings:
                try:
                    with open(document_path, "r", encoding=encoding) as f:
                        document_text = f.read()
                    break
                except (UnicodeDecodeError, LookupError):
                    continue
            
            if document_text is None:
                # Last resort: read as binary and decode with error handling
                with open(document_path, "rb") as f:
                    document_text = f.read().decode('utf-8', errors='replace')
        except Exception as e:
            return {
                "error": f"Failed to read document: {str(e)}",
                "file": document_path,
            }

        # Extract fields
        extracted_fields = self.extractor.extract_all_fields(document_text)

        # Identify missing mandatory fields
        missing_fields = self._get_missing_fields(extracted_fields)

        # Route claim
        recommended_route, reasoning, flags = self.router.route_claim(
            extracted_fields, document_text
        )

        # Compile result
        result = {
            "documentFile": Path(document_path).name,
            "extractedFields": extracted_fields,
            "missingFields": missing_fields,
            "flags": flags,
            "recommendedRoute": recommended_route,
            "reasoning": reasoning,
        }

        return result

    def process_batch(self, documents_dir: str) -> List[Dict[str, Any]]:
        """Process all documents in a directory"""
        results = []
        doc_path = Path(documents_dir)

        if not doc_path.exists():
            print(f"Error: Directory {documents_dir} does not exist")
            return results

        # Process all .txt files
        for txt_file in sorted(doc_path.glob("*.txt")):
            print(f"Processing: {txt_file.name}...", end=" ")
            result = self.process_document(str(txt_file))
            results.append(result)
            if "error" in result:
                print(f"ERROR: {result['error']}")
            else:
                route = result.get("recommendedRoute", "Unknown")
                print(f"✓ Routed to: {route}")

        return results

    def _get_missing_fields(self, extracted_fields: Dict[str, Any]) -> List[str]:
        """Get list of missing fields from extraction result"""
        missing = []

        # Check each section for empty sections
        required_sections = {
            "policyInformation": [
                "policy_number",
                "policyholder_name",
                "effective_date",
            ],
            "incidentInformation": [
                "incident_date",
                "location",
                "description",
            ],
            "claimInformation": ["claim_type", "initial_estimate"],
            "assetDetails": ["asset_type"],
            "involvedParties": ["claimant"],
        }

        for section, required_fields in required_sections.items():
            section_data = extracted_fields.get(section, {})
            for field in required_fields:
                if field not in section_data or section_data[field] is None:
                    # Convert to readable format
                    readable = field.replace("_", " ").title()
                    section_name = section.replace("policyInformation", "Policy") \
                                           .replace("incidentInformation", "Incident") \
                                           .replace("claimInformation", "Claim") \
                                           .replace("assetDetails", "Asset") \
                                           .replace("involvedParties", "Parties")
                    missing.append(f"{section_name}: {readable}")

        return list(set(missing))  # Remove duplicates


def save_results_to_json(results: List[Dict[str, Any]], output_path: str):
    """Save processing results to JSON file"""
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nResults saved to: {output_path}")


def main():
    """Main entry point"""
    import sys

    # Setup paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    documents_dir = project_root / "documents"
    output_dir = project_root / "output"

    # Create output directory
    output_dir.mkdir(exist_ok=True)

    # Initialize agent
    agent = FNOLAgent()

    # Process all documents
    print("=" * 60)
    print("FNOL Document Processing Agent")
    print("=" * 60)
    print(f"Processing documents from: {documents_dir}")
    print()

    results = agent.process_batch(str(documents_dir))

    # Save results
    output_file = output_dir / "fnol_processing_results.json"
    save_results_to_json(results, str(output_file))

    # Print summary
    print("\n" + "=" * 60)
    print("Processing Summary")
    print("=" * 60)
    print(f"Total documents processed: {len(results)}")

    # Count by route
    routes = {}
    for result in results:
        if "error" not in result:
            route = result.get("recommendedRoute", "Unknown")
            routes[route] = routes.get(route, 0) + 1

    print("\nClaims by Route:")
    for route, count in sorted(routes.items()):
        print(f"  {route}: {count}")

    # List flags
    all_flags = set()
    for result in results:
        if "flags" in result:
            all_flags.update(result["flags"])

    if all_flags:
        print("\nFlags Detected:")
        for flag in sorted(all_flags):
            print(f"  - {flag}")


if __name__ == "__main__":
    main()
