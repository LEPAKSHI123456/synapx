"""
FNOL Field Extractor Module
Handles extraction of key fields from FNOL documents using pattern matching
"""

import re
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass, asdict


@dataclass
class PolicyInfo:
    policy_number: str = None
    policyholder_name: str = None
    effective_date: str = None
    expiration_date: str = None


@dataclass
class IncidentInfo:
    incident_date: str = None
    incident_time: str = None
    location: str = None
    description: str = None


@dataclass
class InvolvedParties:
    claimant: str = None
    claimant_contact: str = None
    third_party: str = None
    third_party_contact: str = None


@dataclass
class AssetDetails:
    asset_type: str = None
    asset_id: str = None
    estimated_damage: float = None
    make_model_year: str = None


@dataclass
class ClaimInfo:
    claim_type: str = None
    report_date: str = None
    initial_estimate: float = None
    attachments: str = None


class FNOLExtractor:
    """Extract and parse FNOL document fields"""

    def __init__(self):
        self.policy_info = PolicyInfo()
        self.incident_info = IncidentInfo()
        self.involved_parties = InvolvedParties()
        self.asset_details = AssetDetails()
        self.claim_info = ClaimInfo()

    def extract_all_fields(self, document_text: str) -> Dict[str, Any]:
        """Extract all fields from FNOL document"""
        self._extract_policy_info(document_text)
        self._extract_incident_info(document_text)
        self._extract_involved_parties(document_text)
        self._extract_asset_details(document_text)
        self._extract_claim_info(document_text)

        return {
            "policyInformation": self._non_none_dict(asdict(self.policy_info)),
            "incidentInformation": self._non_none_dict(asdict(self.incident_info)),
            "involvedParties": self._non_none_dict(asdict(self.involved_parties)),
            "assetDetails": self._non_none_dict(asdict(self.asset_details)),
            "claimInformation": self._non_none_dict(asdict(self.claim_info)),
        }

    def _extract_policy_info(self, text: str):
        """Extract policy information"""
        # Policy Number
        policy_match = re.search(r"Policy\s+Number[:\s]+([A-Z0-9\-]+)", text, re.IGNORECASE)
        if policy_match:
            self.policy_info.policy_number = policy_match.group(1).strip()

        # Policyholder Name
        name_match = re.search(
            r"Policyholder\s+Name[:\s]+([A-Za-z\s\.]+?)(?:\n|$)", text, re.IGNORECASE
        )
        if name_match:
            self.policy_info.policyholder_name = name_match.group(1).strip()

        # Effective Date
        eff_match = re.search(
            r"(?:Policy\s+)?Effective\s+Date[:\s]+(\d{1,2}/\d{1,2}/\d{4})",
            text,
            re.IGNORECASE,
        )
        if eff_match:
            self.policy_info.effective_date = eff_match.group(1).strip()

        # Expiration Date
        exp_match = re.search(
            r"(?:Policy\s+)?Expiration\s+Date[:\s]+(\d{1,2}/\d{1,2}/\d{4})",
            text,
            re.IGNORECASE,
        )
        if exp_match:
            self.policy_info.expiration_date = exp_match.group(1).strip()

    def _extract_incident_info(self, text: str):
        """Extract incident information"""
        # Incident Date
        date_match = re.search(
            r"Incident\s+Date[:\s]+(\d{1,2}/\d{1,2}/\d{4})", text, re.IGNORECASE
        )
        if date_match:
            self.incident_info.incident_date = date_match.group(1).strip()

        # Incident Time
        time_match = re.search(
            r"Incident\s+Time[:\s]+(\d{1,2}:\d{2}(?:\s*(?:AM|PM))?)", text, re.IGNORECASE
        )
        if time_match:
            self.incident_info.incident_time = time_match.group(1).strip()

        # Location
        loc_match = re.search(
            r"Incident\s+Location[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if loc_match:
            self.incident_info.location = loc_match.group(1).strip()

        # Description
        desc_match = re.search(
            r"Description[:\s]+([^\n]+(?:\n(?![A-Z\-])[^\n]+)*)", text, re.IGNORECASE
        )
        if desc_match:
            description = desc_match.group(1).strip()
            # Clean up description (remove extra spaces)
            description = re.sub(r"\s+", " ", description)
            self.incident_info.description = description

    def _extract_involved_parties(self, text: str):
        """Extract involved parties information"""
        # Claimant
        claimant_match = re.search(
            r"^Claimant[:\s]+([A-Za-z\s\.]+?)(?:\n|$)", text, re.IGNORECASE | re.MULTILINE
        )
        if claimant_match:
            self.involved_parties.claimant = claimant_match.group(1).strip()

        # Claimant Contact
        contact_match = re.search(
            r"Claimant\s+Contact[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if contact_match:
            self.involved_parties.claimant_contact = contact_match.group(1).strip()

        # Third Party
        third_match = re.search(
            r"Third\s+Party[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if third_match:
            third_party = third_match.group(1).strip()
            if third_party.lower() not in ["n/a", "na", "not applicable"]:
                self.involved_parties.third_party = third_party

        # Third Party Contact
        third_contact_match = re.search(
            r"Third\s+Party\s+Contact[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if third_contact_match:
            contact = third_contact_match.group(1).strip()
            if contact.lower() not in ["n/a", "na", "not available", "not applicable"]:
                self.involved_parties.third_party_contact = contact

    def _extract_asset_details(self, text: str):
        """Extract asset details"""
        # Asset Type
        type_match = re.search(
            r"Asset\s+Type[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if type_match:
            asset_type = type_match.group(1).strip()
            if asset_type.lower() not in ["n/a", "na"]:
                self.asset_details.asset_type = asset_type

        # Asset ID
        id_match = re.search(
            r"Asset\s+ID[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if id_match:
            asset_id = id_match.group(1).strip()
            if asset_id.lower() not in ["n/a", "na"]:
                self.asset_details.asset_id = asset_id

        # Estimated Damage (currency amount)
        damage_match = re.search(
            r"Estimated\s+Damage[:\s]*\$?([\d,]+(?:\.\d{2})?)", text, re.IGNORECASE
        )
        if damage_match:
            try:
                damage_str = damage_match.group(1).replace(",", "")
                self.asset_details.estimated_damage = float(damage_str)
            except ValueError:
                pass

        # Make/Model/Year
        make_match = re.search(
            r"Make/Model/Year[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if make_match:
            self.asset_details.make_model_year = make_match.group(1).strip()

    def _extract_claim_info(self, text: str):
        """Extract claim information"""
        # Claim Type
        type_match = re.search(
            r"Claim\s+Type[:\s]+([^\n]+)", text, re.IGNORECASE
        )
        if type_match:
            self.claim_info.claim_type = type_match.group(1).strip()

        # Report Date
        report_match = re.search(
            r"Report\s+Date[:\s]+(\d{1,2}/\d{1,2}/\d{4})", text, re.IGNORECASE
        )
        if report_match:
            self.claim_info.report_date = report_match.group(1).strip()

        # Initial Estimate
        estimate_match = re.search(
            r"Initial\s+Estimate[:\s]*\$?([\d,]+(?:\.\d{2})?)", text, re.IGNORECASE
        )
        if estimate_match:
            try:
                estimate_str = estimate_match.group(1).replace(",", "")
                self.claim_info.initial_estimate = float(estimate_str)
            except ValueError:
                pass

        # Attachments
        attach_match = re.search(
            r"Attachments?[:\s]+([^\n]+(?:\n(?!^[A-Z])[^\n]+)*)", text, re.IGNORECASE
        )
        if attach_match:
            attachments = attach_match.group(1).strip()
            attachments = re.sub(r"\s+", " ", attachments)
            self.claim_info.attachments = attachments

    @staticmethod
    def _non_none_dict(data: dict) -> dict:
        """Remove None values from dictionary"""
        return {k: v for k, v in data.items() if v is not None}
