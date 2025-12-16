"""
FNOL Routing Engine
Routes claims based on rules: damage amount, missing fields, fraud indicators, claim type
"""

import re
from typing import Dict, List, Any, Tuple


class RoutingEngine:
    """Routes and classifies claims based on routing rules"""

    # Mandatory fields that must be present for normal processing
    MANDATORY_FIELDS = [
        "policy_number",
        "policyholder_name",
        "incident_date",
        "location",
        "description",
        "claimant",
        "claim_type",
        "initial_estimate",
    ]

    # Fraud keywords to identify suspicious claims
    FRAUD_KEYWORDS = [
        "fraud",
        "staged",
        "inconsistent",
        "suspicious",
        "collusion",
        "intentional",
        "deliberate",
    ]

    # Damage thresholds (in dollars)
    FAST_TRACK_THRESHOLD = 25000

    def __init__(self):
        self.routing_decision = ""
        self.reasoning = []
        self.flags = []

    def route_claim(
        self, extracted_fields: Dict[str, Any], original_text: str
    ) -> Tuple[str, str, List[str]]:
        """
        Route claim based on extracted fields and rules
        Returns: (routing_decision, reasoning, flags)
        """
        self.routing_decision = ""
        self.reasoning = []
        self.flags = []

        # Extract data for analysis
        flat_fields = self._flatten_fields(extracted_fields)
        missing_fields = self._identify_missing_fields(flat_fields)
        fraud_score = self._analyze_fraud_indicators(original_text, extracted_fields)
        damage_amount = self._get_damage_amount(extracted_fields)
        claim_type = self._get_claim_type(extracted_fields)

        # Apply routing rules
        self._apply_routing_rules(
            missing_fields, fraud_score, damage_amount, claim_type
        )

        return self.routing_decision, self._format_reasoning(), self.flags

    def _apply_routing_rules(
        self,
        missing_fields: List[str],
        fraud_score: float,
        damage_amount: float,
        claim_type: str,
    ):
        """Apply routing decision logic based on rules"""

        # Rule 1: Missing mandatory fields → Manual Review
        if missing_fields:
            self.routing_decision = "Manual Review"
            self.reasoning.append(
                f"Missing mandatory fields: {', '.join(missing_fields)}"
            )
            self.flags.append("MISSING_MANDATORY_FIELDS")
            return

        # Rule 2: High fraud score → Investigation Flag
        if fraud_score >= 0.7:
            self.routing_decision = "Investigation Queue"
            self.reasoning.append(
                f"High fraud risk detected (score: {fraud_score:.2f}). Document contains suspicious language and indicators."
            )
            self.flags.append("FRAUD_SUSPECTED")
            return

        # Rule 3: Injury claim → Specialist Queue
        if claim_type and "injury" in claim_type.lower():
            self.routing_decision = "Specialist Queue"
            self.reasoning.append(
                f"Claim type '{claim_type}' requires specialist assessment."
            )
            self.flags.append("SPECIALIST_REQUIRED")
            return

        # Rule 4: Low damage amount → Fast Track
        if damage_amount and damage_amount < self.FAST_TRACK_THRESHOLD:
            self.routing_decision = "Fast-Track Processing"
            self.reasoning.append(
                f"Estimated damage (${damage_amount:,.2f}) is below fast-track threshold (${self.FAST_TRACK_THRESHOLD:,})."
            )
            self.flags.append("FAST_TRACK_ELIGIBLE")
            return

        # Rule 5: High damage → Standard Processing
        if damage_amount and damage_amount >= self.FAST_TRACK_THRESHOLD:
            self.routing_decision = "Standard Processing"
            self.reasoning.append(
                f"Estimated damage (${damage_amount:,.2f}) exceeds fast-track threshold. Requires detailed review."
            )
            self.flags.append("HIGH_VALUE_CLAIM")
            return

        # Default routing
        self.routing_decision = "Standard Processing"
        self.reasoning.append("Claim meets baseline requirements for standard processing.")

    def _identify_missing_fields(self, flat_fields: Dict[str, Any]) -> List[str]:
        """Identify missing mandatory fields"""
        missing = []
        for field in self.MANDATORY_FIELDS:
            if field not in flat_fields or flat_fields[field] is None:
                # Convert snake_case to readable format
                readable_field = field.replace("_", " ").title()
                missing.append(readable_field)
        return missing

    def _analyze_fraud_indicators(self, original_text: str, extracted_fields: Dict[str, Any]) -> float:
        """
        Analyze document for fraud indicators
        Returns fraud score 0.0-1.0
        """
        score = 0.0
        text_lower = original_text.lower()

        # Check for fraud keywords
        fraud_keyword_count = sum(
            1 for keyword in self.FRAUD_KEYWORDS if keyword in text_lower
        )
        if fraud_keyword_count > 0:
            score += min(fraud_keyword_count * 0.2, 0.6)

        # Check for inconsistent timeline
        if "inconsistent" in text_lower or "timeline" in text_lower:
            if any(word in text_lower for word in ["inconsistent", "staged"]):
                score += 0.3

        # Check for suspicious language patterns
        suspicious_patterns = [
            r"red flag",
            r"fraud.*investigation",
            r"police.*involvement",
        ]
        for pattern in suspicious_patterns:
            if re.search(pattern, text_lower):
                score += 0.15

        return min(score, 1.0)

    def _get_damage_amount(self, extracted_fields: Dict[str, Any]) -> float:
        """Extract damage amount from fields"""
        asset_details = extracted_fields.get("assetDetails", {})
        damage = asset_details.get("estimated_damage")
        
        if damage is None:
            claim_info = extracted_fields.get("claimInformation", {})
            damage = claim_info.get("initial_estimate")
        
        return damage

    def _get_claim_type(self, extracted_fields: Dict[str, Any]) -> str:
        """Extract claim type from fields"""
        claim_info = extracted_fields.get("claimInformation", {})
        return claim_info.get("claim_type", "").lower()

    def _flatten_fields(self, extracted_fields: Dict[str, Any]) -> Dict[str, Any]:
        """Flatten nested field structure for easier checking"""
        flat = {}
        for section, fields in extracted_fields.items():
            if isinstance(fields, dict):
                for key, value in fields.items():
                    flat[key] = value
        return flat

    def _format_reasoning(self) -> str:
        """Format reasoning into a concise explanation"""
        return " ".join(self.reasoning)
