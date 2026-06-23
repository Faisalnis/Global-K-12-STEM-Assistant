# models/llm_utils.py

import os
import re
import json
import logging

logger = logging.getLogger(__name__)

def load_prompt_template(template_name: str) -> str:
    """
    Loads a prompt template text file from the prompts/ directory.
    
    Args:
        template_name (str): Name of the file (e.g., 'curriculum_prompt.txt')
        
    Returns:
        str: Raw prompt template contents.
    """
    # Go up one level to capstone root, then prompts/
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_path = os.path.join(base_dir, "prompts", template_name)
    
    if not os.path.exists(prompt_path):
        raise FileNotFoundError(f"Prompt template not found at: {prompt_path}")
        
    with open(prompt_path, "r", encoding="utf-8") as f:
        return f.read()

def render_prompt(template_content: str, variables: dict) -> str:
    """
    Safely renders the prompt template by formatting placeholders with provided variables.
    
    Args:
        template_content (str): Raw template string.
        variables (dict): Key-value pairs for substitution.
        
    Returns:
        str: Formatted prompt.
    """
    # Standard format will fail if double curly braces are not escaped, 
    # but since our prompt templates use double curly braces {{ }} for JSON structural descriptions,
    # python's str.format() treats them as single curly braces. This is perfect.
    try:
        return template_content.format(**variables)
    except KeyError as e:
        logger.error(f"Missing required variable for prompt formatting: {e}")
        # Fallback to key-by-key replacement if standard format fails
        rendered = template_content
        for k, v in variables.items():
            rendered = rendered.replace(f"{{{k}}}", str(v))
        return rendered

def clean_and_parse_json(model_output: str) -> dict:
    """
    Cleans raw model outputs (removing markdown code blocks like ```json ... ```)
    and parses it into a Python dictionary.
    
    Args:
        model_output (str): Raw string output from LLM/client.
        
    Returns:
        dict: Parsed JSON data.
    """
    if not model_output:
        return {}

    # Strip whitespace
    content = model_output.strip()

    # Match code blocks: ```json ... ``` or ``` ... ```
    match = re.search(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL | re.IGNORECASE)
    if match:
        content = match.group(1).strip()

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        logger.error(f"JSON decoding failed: {e}. Raw content length: {len(model_output)}")
        # Try a relaxed parse if there's minor syntax issues
        try:
            # Strip trailing/leading spaces or brackets
            content_cleaned = re.sub(r"^\s*\[|\]\s*$", "", content)
            return json.loads(content_cleaned)
        except Exception:
            # Return a simple dictionary indicating failure and saving raw response
            return {
                "error": "Failed to parse structured JSON from model output.",
                "raw_text": model_output
            }
