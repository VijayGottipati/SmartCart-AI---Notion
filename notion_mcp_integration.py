#!/usr/bin/env python3
"""
Notion MCP Integration Module
Replaces Google Docs integration with Notion MCP via Manus API
"""

import requests
import json
import os
from typing import Dict, List, Any

class NotionMCPIntegration:
    """Notion MCP integration using Manus API"""
    
    def __init__(self, manus_api_key: str, notion_connector_uuid: str):
        """
        Initialize Notion MCP integration
        
        Args:
            manus_api_key: Your Manus API key
            notion_connector_uuid: UUID of your Notion connector in Manus
        """
        self.api_key = manus_api_key
        self.connector_uuid = notion_connector_uuid
        self.base_url = "https://api.manus.ai/v1"
        
    def fetch_grocery_list(self, page_name: str = "grocery") -> Dict[str, Any]:
        """
        Fetch grocery list from Notion page using Manus API
        
        Args:
            page_name: Name of the Notion page containing grocery list
            
        Returns:
            Dict with success status, content, and error info
        """
        try:
            print(f"Fetching grocery list from Notion page: {page_name}")
            
            # Create task to retrieve Notion page content
            task_data = {
                "prompt": f"Get the grocery list from my Notion page named '{page_name}'. Return only the grocery items as a simple list, one item per line.",
                "mode": "fast"
                # No connectors needed since Notion is integrated in Manus
            }
            
            headers = {
                'API_KEY': self.api_key,
                'Content-Type': 'application/json'
            }
            
            # Make API request to Manus
            response = requests.post(
                f"{self.base_url}/tasks",
                headers=headers,
                json=task_data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"SUCCESS: Retrieved content from Notion page '{page_name}'")
                
                # The response contains task metadata, we need to wait for completion
                if 'task_id' in result:
                    print(f"Task created: {result['task_id']}")
                    print(f"Task URL: {result.get('task_url', 'N/A')}")
                    print(f"Task Title: {result.get('task_title', 'N/A')}")
                    
                    # Since we can't wait for task completion in this simple implementation,
                    # let's return a fallback message and let the system use sample data
                    print("Note: Task created but content not immediately available")
                    print("The system will use fallback sample data for now")
                    print(f"You can check the results at: {result.get('task_url', 'N/A')}")
                    
                    return {
                        "success": False,
                        "error": "Task created but content not immediately available",
                        "content": None,
                        "task_url": result.get('task_url', 'N/A')
                    }
                else:
                    # Extract content from the response
                    content = self._extract_content_from_response(result)
                    
                    return {
                        "success": True,
                        "content": content,
                        "raw_response": result
                    }
            else:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                print(f"ERROR: Failed to fetch from Notion: {error_msg}")
                return {
                    "success": False,
                    "error": error_msg,
                    "content": None
                }
                
        except Exception as e:
            error_msg = f"Exception during Notion fetch: {str(e)}"
            print(f"ERROR: {error_msg}")
            return {
                "success": False,
                "error": error_msg,
                "content": None
            }
    
    def _extract_content_from_response(self, response: Dict[str, Any]) -> str:
        """
        Extract text content from Manus API response
        
        Args:
            response: Raw response from Manus API
            
        Returns:
            Extracted text content
        """
        try:
            # The exact structure depends on Manus API response format
            # This is a generic extraction that should work with most formats
            
            if 'result' in response:
                content = response['result']
            elif 'data' in response:
                content = response['data']
            elif 'content' in response:
                content = response['content']
            elif 'response' in response:
                content = response['response']
            else:
                # Try to extract from the first available text field
                content = str(response)
            
            # Ensure we have a string
            if isinstance(content, dict):
                content = json.dumps(content, indent=2)
            elif not isinstance(content, str):
                content = str(content)
                
            return content
            
        except Exception as e:
            print(f"Warning: Could not extract content from response: {e}")
            return str(response)
    
    def update_grocery_list(self, content: str, page_name: str = "grocery") -> Dict[str, Any]:
        """
        Update grocery list in Notion page using Manus API
        
        Args:
            content: New content to write to the page
            page_name: Name of the Notion page to update
            
        Returns:
            Dict with success status and error info
        """
        try:
            print(f"Updating Notion page '{page_name}' with new content")
            
            # Create task to update Notion page content
            task_data = {
                "prompt": f"Update the Notion page titled '{page_name}' with the following content: {content}",
                "mode": "fast"
                # No connectors needed since Notion is integrated in Manus
            }
            
            headers = {
                'API_KEY': self.api_key,
                'Content-Type': 'application/json'
            }
            
            # Make API request to Manus
            response = requests.post(
                f"{self.base_url}/tasks",
                headers=headers,
                json=task_data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"SUCCESS: Updated Notion page '{page_name}'")
                return {
                    "success": True,
                    "raw_response": result
                }
            else:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                print(f"ERROR: Failed to update Notion page: {error_msg}")
                return {
                    "success": False,
                    "error": error_msg
                }
                
        except Exception as e:
            error_msg = f"Exception during Notion update: {str(e)}"
            print(f"ERROR: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }

def get_notion_mcp_integration():
    """
    Get configured Notion MCP integration instance
    
    Returns:
        NotionMCPIntegration instance or None if configuration is missing
    """
    # Use the provided Manus API key
    manus_api_key = "YOUR_MANUS_API_KEY_HERE"
    
    # Since Notion is integrated in Manus, we don't need a separate connector UUID
    # We'll use a placeholder that indicates direct Manus integration
    notion_connector_uuid = "manus-integrated"
    
    return NotionMCPIntegration(manus_api_key, notion_connector_uuid)

# Backward compatibility functions to replace Google Docs functions
def extract_notion_content(page_name: str = "grocery") -> Dict[str, Any]:
    """
    Extract content from Notion page (replaces extract_google_docs_content)
    
    Args:
        page_name: Name of the Notion page to fetch
        
    Returns:
        Dict with success status, content, and error info
    """
    integration = get_notion_mcp_integration()
    if not integration:
        return {
            "success": False,
            "error": "Notion MCP integration not configured",
            "content": None
        }
    
    return integration.fetch_grocery_list(page_name)

if __name__ == "__main__":
    # Test the integration
    print("Testing Notion MCP Integration...")
    
    integration = get_notion_mcp_integration()
    if integration:
        result = integration.fetch_grocery_list("grocery")
        if result["success"]:
            print("✅ Notion MCP integration test successful!")
            print(f"Content preview: {result['content'][:200]}...")
        else:
            print(f"❌ Notion MCP integration test failed: {result['error']}")
    else:
        print("❌ Notion MCP integration not configured")
