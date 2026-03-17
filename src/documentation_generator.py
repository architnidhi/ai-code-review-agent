import ast
import openai

class DocumentationGenerator:
    def __init__(self, openai_key: str):
        openai.api_key = openai_key
    
    async def generate_docs(self, code: str, filename: str) -> str:
        """Generate documentation for code"""
        
        # Parse code structure
        tree = ast.parse(code)
        functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        
        doc_prompt = f"""
        Generate comprehensive documentation for this {filename}:
        
        Code:
        {code}
        
        Functions found: {[f.name for f in functions]}
        Classes found: {[c.name for c in classes]}
        
        Provide:
        1. Overview of the module
        2. Function descriptions with parameters and return values
        3. Class descriptions and methods
        4. Usage examples
        5. Notes on edge cases and exceptions
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a technical documentation expert."},
                {"role": "user", "content": doc_prompt}
            ]
        )
        
        return response.choices[0].message.content
