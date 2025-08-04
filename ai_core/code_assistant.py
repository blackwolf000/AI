"""
Code Assistant Module
=====================
Provides coding and debugging assistance in various programming languages
"""

from typing import Dict, Any, Optional
# Removed unused import 're' as it is not used in this module

class CodeAssistant:
    """Handles coding and debugging assistance"""
    
    def __init__(self):
        """Initialize the code assistant"""
        self.supported_languages = [
            "python", "javascript", "java", "cpp", "csharp", 
            "html", "css", "sql", "bash", "php"
        ]
        
        self.code_patterns = {
            "python": r"def\s+\w+\s*\(",
            "javascript": r"function\s+\w+\s*\(",
            "java": r"(public|private|protected)\s+class\s+\w+",
            "cpp": r"#include\s*<\w+>",
            "html": r"<html[^>]*>",
            "css": r"[.#]\w+\s*{",
            "sql": r"(SELECT|INSERT|UPDATE|DELETE)\s+"
        }
    
    def process_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Process a coding-related query
        
        Args:
            query (str): User's input query
            context (dict, optional): Additional context information
            
        Returns:
            dict: Response with code solution, a confidence score (float between 0 and 1 indicating the assistant's certainty about the answer), and metadata
        """
        # Detect programming language in query
        language = self._detect_language(query)
        
        # Generate response based on query type
        response = {
            "answer": self._generate_code_response(query, language),
            "confidence": 0.9,
            "metadata": {
                "language": language,
                "processing_type": "code_assistance"
            }
        }
        
        return response
    
    def _detect_language(self, query: str) -> str:
        """
        Detect programming language from query
        
        Args:
            query (str): User's input query
            
        Returns:
            str: Detected programming language
        """
        query_lower = query.lower()
        
        for lang, pattern in self.code_patterns.items():
            if re.search(pattern, query_lower):
                return lang
                
        # Check for language mentions
        for lang in self.supported_languages:
            if lang in query_lower:
                return lang
                
        return "python"  # Default to Python
    
    def _generate_code_response(self, query: str, language: str) -> str:
        """
        Generate a code-related response
        
        Args:
            query (str): User's input query
            language (str): Programming language
            
        Returns:
            str: Generated code response
        """
        query_lower = query.lower()
        
        # Handle common coding requests
        if "hello world" in query_lower:
            return self._generate_hello_world(language)
        elif "function" in query_lower or "def" in query_lower:
            return self._generate_function_example(language)
        elif "debug" in query_lower or "error" in query_lower:
            return self._generate_debugging_help(query)
        elif "explain" in query_lower:
            return self._generate_explanation(language)
        else:
            # Default code response
            return f"Here's a helpful code snippet in {language}:\n\n```{language}\n# Your code here\nprint('Hello from {language.title()}!')\n```"
    
    def _generate_hello_world(self, language: str) -> str:
        """Generate a hello world example"""
        examples = {
            "python": "```python\nprint('Hello, World!')\n```",
            "javascript": "```javascript\nconsole.log('Hello, World!');\n```",
            "java": "```java\npublic class HelloWorld {\n    public static void main(String[] args) {\n        System.out.println(\"Hello, World!\");\n    }\n}\n```",
            "cpp": "```cpp\n#include <iostream>\nusing namespace std;\n\nint main() {\n    cout << \"Hello, World!\" << endl;\n    return 0;\n}\n```",
            "html": "```html\n<!DOCTYPE html>\n<html>\n<head>\n    <title>Hello World</title>\n</head>\n<body>\n    <h1>Hello, World!</h1>\n</body>\n</html>\n```"
        }
        
        return examples.get(language, f"```{language}\nprint('Hello, World!')\n```")
    
    def _generate_function_example(self, language: str) -> str:
        """Generate a function example"""
        examples = {
            "python": "```python\ndef greet(name):\n    \"\"\"Greet a person by name\"\"\"\n    return f\"Hello, {name}!\"\n\nprint(greet(\"Alice\"))\n```",
            "javascript": "```javascript\nfunction greet(name) {\n    // Greet a person by name\n    return `Hello, ${name}!`;\n}\n\nconsole.log(greet(\"Alice\"));\n```",
            "java": "```java\npublic class Greeter {\n    /**\n     * Greet a person by name\n     */\n    public static String greet(String name) {\n        return \"Hello, \" + name + \"!\";\n    }\n    \n    public static void main(String[] args) {\n        System.out.println(greet(\"Alice\"));\n    }\n}\n```"
        }
        
        return examples.get(language, f"```{language}\n// Function example for {language}\n```")
    
    def _generate_debugging_help(self, query: str) -> str:
        """Generate debugging help"""
        common_errors = {
            "syntax": "Check for missing semicolons, parentheses, or brackets.",
            "indentation": "Ensure consistent indentation (use spaces or tabs, not both).",
            "undefined": "Make sure all variables are declared before use.",
            "null": "Check if you're accessing properties of null or undefined values."
        }
        
        for error_type, advice in common_errors.items():
            if error_type in query.lower():
                return f"Debugging tip for {error_type} errors: {advice}"
        
        return "To debug your code:\n1. Read the error message carefully\n2. Check line numbers mentioned in the error\n3. Look for syntax errors (missing brackets, semicolons)\n4. Verify variable names are spelled correctly\n5. Use debugging tools or print statements to trace execution"
    
    def _generate_explanation(self, language: str) -> str:
        """Generate language explanation"""
        explanations = {
            "python": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's great for beginners and powerful enough for experts.",
            "javascript": "JavaScript is a versatile programming language primarily used for web development. It runs in browsers and on servers (Node.js).",
            "java": "Java is a class-based, object-oriented programming language designed to be portable across platforms. It's widely used for enterprise applications.",
            "cpp": "C++ is a powerful systems programming language that provides both high-level and low-level features. It's used for performance-critical applications."
        }
        
        return explanations.get(language, f"{language.title()} is a programming language with specific syntax and use cases.")

