"""
Azure Foundry Integration Module
Handles communication with Microsoft Foundry API
"""

import os
import requests
import json
from typing import Dict, Any, Optional

class AzureFoundryClient:
    """Client for Azure Foundry/Synapse API"""
    
    def __init__(self):
        """Initialize Azure Foundry client with credentials from environment"""
        self.api_key = os.getenv('AZURE_API_KEY')
        self.endpoint = os.getenv('AZURE_ENDPOINT')
        self.session = requests.Session()
        
        if not self.api_key or not self.endpoint:
            raise ValueError("Missing Azure credentials. Set AZURE_API_KEY and AZURE_ENDPOINT environment variables.")
        
        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}',
            'User-Agent': 'FNOL-Agent/1.0'
        })
    
    def submit_document(self, document_text: str, metadata: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Submit document to Azure Foundry for processing
        
        Args:
            document_text: The document content
            metadata: Optional metadata about the document
            
        Returns:
            Response from Azure Foundry API
        """
        try:
            payload = {
                'document': document_text,
                'metadata': metadata or {},
                'type': 'fnol_claim'
            }
            
            response = self.session.post(
                f"{self.endpoint}/documents",
                json=payload,
                timeout=30
            )
            
            response.raise_for_status()
            return {
                'success': True,
                'data': response.json(),
                'status_code': response.status_code
            }
            
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'status_code': getattr(e.response, 'status_code', None)
            }
    
    def get_processing_status(self, document_id: str) -> Dict[str, Any]:
        """
        Get processing status of a submitted document
        
        Args:
            document_id: ID of the document
            
        Returns:
            Processing status from Azure Foundry
        """
        try:
            response = self.session.get(
                f"{self.endpoint}/documents/{document_id}/status",
                timeout=30
            )
            
            response.raise_for_status()
            return {
                'success': True,
                'data': response.json(),
                'status_code': response.status_code
            }
            
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'status_code': getattr(e.response, 'status_code', None)
            }
    
    def get_document_result(self, document_id: str) -> Dict[str, Any]:
        """
        Get processed result of a document
        
        Args:
            document_id: ID of the document
            
        Returns:
            Processed document data from Azure Foundry
        """
        try:
            response = self.session.get(
                f"{self.endpoint}/documents/{document_id}/result",
                timeout=30
            )
            
            response.raise_for_status()
            return {
                'success': True,
                'data': response.json(),
                'status_code': response.status_code
            }
            
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'status_code': getattr(e.response, 'status_code', None)
            }
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check if Azure Foundry API is accessible
        
        Returns:
            Health check result
        """
        try:
            response = self.session.get(
                f"{self.endpoint}/health",
                timeout=10
            )
            
            return {
                'success': response.status_code == 200,
                'status_code': response.status_code,
                'message': 'Azure Foundry API is accessible'
            }
            
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Azure Foundry API is not accessible'
            }
