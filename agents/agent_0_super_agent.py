"""
Agent 0: Super Agent
Initializes the test plan and validates inputs.
"""

from typing import Dict, Any


def agent_0_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Initialize test plan and validate configuration.
    
    This agent:
    1. Validates that all required inputs are present
    2. Sets up the test plan
    3. Logs the configuration
    """
    print("\n" + "="*60)
    print("🤖 Agent 0: Super Agent - Initializing Test Plan")
    print("="*60)
    
    # Validate required fields
    figma_key = state.get("figma_access_token", "")
    figma_file = state.get("figma_file_key", "")
    website_url = state.get("website_url", "")
    execution_id = state.get("execution_id", "")
    hf_token = state.get("hf_token", "")
    
    errors = []
    if not figma_key:
        errors.append("Missing Figma API Key")
    if not figma_file:
        errors.append("Missing Figma File ID")
    if not website_url:
        errors.append("Missing Website URL")
    
    if errors:
        error_msg = "Validation failed: " + ", ".join(errors)
        print(f"  ❌ {error_msg}")
        return {
            "status": "validation_failed",
            "error_message": error_msg,
            "logs": state.get("logs", []) + [f"❌ {error_msg}"]
        }
    
    # Log configuration
    print(f"  ✅ Figma API Key: {'*' * 20}...{figma_key[-4:] if len(figma_key) > 4 else '****'}")
    print(f"  ✅ Figma File ID: {figma_file}")
    print(f"  ✅ Website URL: {website_url}")
    print(f"  ✅ Execution ID: {execution_id}")
    print(f"  ✅ HF Token: {'Provided' if hf_token else 'Not provided (basic mode)'}")
    
    # Define test plan
    test_plan = {
        "viewports": ["desktop", "mobile"],
        "desktop_width": 1440,
        "mobile_width": 375,
        "checks": [
            "layout_comparison",
            "color_comparison", 
            "visual_diff_overlay"
        ]
    }
    
    print(f"\n  📋 Test Plan:")
    print(f"     • Viewports: {test_plan['viewports']}")
    print(f"     • Desktop width: {test_plan['desktop_width']}px")
    print(f"     • Mobile width: {test_plan['mobile_width']}px")
    print(f"     • Checks: {len(test_plan['checks'])} types")
    
    logs = state.get("logs", [])
    logs.append("✅ Test plan initialized")
    logs.append(f"   Viewports: desktop ({test_plan['desktop_width']}px), mobile ({test_plan['mobile_width']}px)")
    
    return {
        "status": "plan_ready",
        "logs": logs
    }
