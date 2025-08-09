#!/usr/bin/env python3
"""
Test AI Dev Partner MCP Server
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

from server import analyze_code_quality, suggest_refactoring, generate_smart_templates, create_collaboration_session

def test_ai_dev_partner():
    print("Testing AI Dev Partner MCP Server")
    print("=" * 40)
    
    # Create test code file
    test_code = '''def complex_function(a, b, c):
    if a > 0:
        if b > 0:
            if c > 0:
                return a + b + c
            else:
                return a + b
        else:
            return a
    else:
        return 0
'''
    
    with open("test_code.py", "w") as f:
        f.write(test_code)
    
    # Test 1: Code analysis
    print("\n1. Testing code quality analysis...")
    result = analyze_code_quality("test_code.py", "python")
    if "error" not in result:
        print(f"PASS: Quality score: {result['quality_score']}/100, Complexity: {result['complexity_score']}")
    else:
        print(f"FAIL: {result['error']}")
    
    # Test 2: Refactoring suggestions
    print("\n2. Testing refactoring suggestions...")
    result = suggest_refactoring("test_code.py", "functions")
    if "error" not in result:
        print(f"PASS: Generated {result['total_suggestions']} suggestions")
    else:
        print(f"FAIL: {result['error']}")
    
    # Test 3: Template generation
    print("\n3. Testing template generation...")
    result = generate_smart_templates("class", "python", name="TestClass")
    if "error" not in result:
        print(f"PASS: Generated {result['template_type']} template ({len(result['template_content'])} chars)")
    else:
        print(f"FAIL: {result['error']}")
    
    # Test 4: Collaboration
    print("\n4. Testing collaboration features...")
    result = create_collaboration_session("Test Session", ["Alice", "Bob"])
    if "error" not in result:
        print(f"PASS: Created session: {result['session_id']}")
    else:
        print(f"FAIL: {result['error']}")
    
    # Cleanup
    if os.path.exists("test_code.py"):
        os.remove("test_code.py")
    
    print("\n" + "=" * 40)
    print("AI Dev Partner MCP Server test completed!")

if __name__ == "__main__":
    test_ai_dev_partner()