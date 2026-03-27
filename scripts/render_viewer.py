#!/usr/bin/env python3
import json
import argparse
import sys
import os

def render_html(json_path: str, template_path: str, output_path: str):
    """
    Reads the ontology JSON, reads the 3D HTML template,
    injects the JSON data into the template, and writes the final interactive HTML.
    """
    if not os.path.exists(json_path):
        print(f"Error: Ontology JSON file not found at {json_path}")
        sys.exit(1)
        
    if not os.path.exists(template_path):
        print(f"Error: HTML template not found at {template_path}")
        sys.exit(1)

    with open(json_path, 'r', encoding='utf-8') as jf:
        ontology_data = jf.read()
        
    with open(template_path, 'r', encoding='utf-8') as tf:
        html_content = tf.read()

    # Search for the injection token and replace the block
    start_anchor = "const ontologyData = /* INJECT_DATA_HERE */ {"
    end_anchor = "};"
    
    if "/* INJECT_DATA_HERE */" not in html_content:
        print("Error: Could not find injection token in HTML template.")
        sys.exit(1)
        
    # Simple replacement: we replace the placeholder definition with the actual JSON string
    # We find the placeholder line and replace the whole block (assuming the template uses the exact comment format)
    import re
    # We replace the placeholder and the default object with the pure json
    pattern = re.compile(r"const ontologyData = /\* INJECT_DATA_HERE \*/ \{.*?\};", re.DOTALL)
    
    # Check if pattern matches, if not do a simple replace
    if pattern.search(html_content):
        injected_html = pattern.sub(f"const ontologyData = {ontology_data};", html_content)
    else:
        # Fallback simple replace
        print("Warning: regex pattern failed. Using simple string replace.")
        injected_html = html_content.replace(
            "/* INJECT_DATA_HERE */", 
            ontology_data
        )

    with open(output_path, 'w', encoding='utf-8') as outf:
        outf.write(injected_html)

    print(f"✅ Success! 3D Graph Viewer generated at: {output_path}")
    print(f"👉 Open {output_path} in your browser to interact with the Knowledge Ontology.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the 3D Ontology HTML viewer.")
    parser.add_argument("--json", required=True, help="Path to ontology.json")
    parser.add_argument("--template", required=True, help="Path to force_graph_3d.html")
    parser.add_argument("--out", required=True, help="Path for output HTML file")
    
    args = parser.parse_args()
    render_html(args.json, args.template, args.out)
