# models/gemini_client.py

import os
import re
import json
import logging
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class GeminiClient:
    """
    Direct HTTP Client for Google Gemini 1.5 Flash API.
    Employs a fully parameterized local mock fallback engine if no key is configured.
    """

    def __init__(self):
        # Read API key from environment
        self.api_key = os.environ.get("GEMINI_API_KEY")
        if self.api_key:
            self.api_key = self.api_key.strip()
            # Handle empty environment variables
            if not self.api_key or self.api_key.lower() == "none":
                self.api_key = None
        
        self.model = "gemini-1.5-flash"
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"

    def is_mock_mode(self) -> bool:
        """Returns True if the client is running in Mock Fallback Mode."""
        return self.api_key is None

    def generate(self, prompt: str, expected_structure: str = "json") -> str:
        """
        Sends prompt to Gemini API. If the API key is missing, or the call fails,
        runs the local mock engine.
        """
        if self.is_mock_mode():
            logger.warning("GEMINI_API_KEY not found. Running in Mock Fallback Mode.")
            return self._generate_mock(prompt)

        headers = {
            "Content-Type": "application/json"
        }
        
        # Build contents payload
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }
        
        # Request JSON output structure if expected
        if expected_structure == "json":
            payload["generationConfig"] = {
                "responseMimeType": "application/json"
            }

        try:
            response = requests.post(f"{self.url}?key={self.api_key}", headers=headers, json=payload, timeout=25)
            if response.status_code == 200:
                resp_json = response.json()
                text = resp_json["candidates"][0]["content"]["parts"][0]["text"]
                return text.strip()
            else:
                logger.error(f"Gemini API error ({response.status_code}): {response.text}")
                return self._generate_mock(prompt)
        except Exception as e:
            logger.error(f"Gemini connection failed: {e}. Falling back to mock data.")
            return self._generate_mock(prompt)

    def _generate_mock(self, prompt: str) -> str:
        """
        Extracts parameters from the prompt and generates highly tailored
        mock JSON responses to support all sub-agents offline.
        """
        # Helper to extract values from the prompt format
        def extract(field_name: str) -> str:
            match = re.search(rf"{field_name}:\s*(.*)", prompt, re.IGNORECASE)
            return match.group(1).strip() if match else ""

        grade = extract("Grade") or "Middle School (Grades 6-8)"
        subject = extract("Subject") or "Science"
        topic = extract("Topic") or "STEM Topic"
        language = extract("Language") or "English"
        notes = extract("Additional Notes / Constraints") or extract("Additional Notes") or ""

        # Remove markup or braces from grade/subject/topic if any
        grade = re.sub(r'[\{\}]', '', grade)
        subject = re.sub(r'[\{\}]', '', subject)
        topic = re.sub(r'[\{\}]', '', topic)
        language = re.sub(r'[\{\}]', '', language)

        # Detect which agent is calling by looking at keywords in the expected JSON schema
        if "standards_alignment" in prompt:
            # Curriculum Agent Mock
            standards = []
            
            # Simple heuristic standards mapping matching subject
            sub_low = subject.lower()
            if "sci" in sub_low:
                standards = [
                    {"code": "MS-PS2-2", "description": f"Plan an investigation to provide evidence of {topic} mechanics."},
                    {"code": "MS-PS2-1", "description": f"Apply physical concepts of {topic} to design colliding/interacting systems."}
                ]
            elif "tech" in sub_low or "comput" in sub_low or "cod" in sub_low:
                standards = [
                    {"code": "CSTA-2-AP-10", "description": f"Use algorithms and logic routines to resolve issues with {topic}."},
                    {"code": "CSTA-2-AP-15", "description": f"Test and refine control pathways for {topic} systems."}
                ]
            elif "engin" in sub_low or "maker" in sub_low or "robot" in sub_low:
                standards = [
                    {"code": "MS-ETS1-2", "description": f"Evaluate competing design solutions for {topic} challenges."},
                    {"code": "MS-ETS1-4", "description": f"Develop a model to generate data for iterative testing of {topic}."}
                ]
            else: # Math
                standards = [
                    {"code": "CCSS.MATH.CONTENT.8.F.A.1", "description": f"Model mathematical relationships and variables in {topic}."},
                    {"code": "CCSS.MATH.CONTENT.8.EE.C.7", "description": f"Solve linear equations representation of {topic} factors."}
                ]

            mock_response = {
                "grade_level": grade,
                "subject": subject,
                "topic": topic,
                "language": language,
                "standards_alignment": standards,
                "learning_objectives": [
                    f"Analyze the fundamental behaviors and operations of {topic} within a {grade} scope. [Mock]",
                    f"Perform interactive building or coding projects to demonstrate {topic} properties. [Mock]",
                    f"Evaluate data and troubleshoot failure points in systems involving {topic}. [Mock]"
                ],
                "key_vocabulary": [topic, "System Integration", "Variables", "Verification", "Optimization"],
                "framework_context": f"K-12 STEM Standards ({subject}) & Next Generation Benchmarks"
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        elif "lesson_sequence" in prompt:
            # Lesson Planner Agent Mock
            mock_response = {
                "lesson_title": f"Inquiry Into {topic} for {grade} ({language}) [Mock]",
                "pedagogical_model": "5E Inquiry Framework",
                "estimated_duration": "60 Minutes",
                "materials_required": [
                    "Cardboard, tape, and scissors",
                    f"Materials related to {topic}",
                    "Measurement logs and graphing paper"
                ],
                "lesson_sequence": {
                    "engage": {
                        "title": "1. Engage (10 Minutes)",
                        "description": f"Present a real-world puzzle related to {topic}. Prompt class: 'What happens when we change key variables?'"
                    },
                    "explore": {
                        "title": "2. Explore (20 Minutes)",
                        "description": f"Students work in groups to construct models or draft algorithms representing {topic} properties."
                    },
                    "explain": {
                        "title": "3. Explain (15 Minutes)",
                        "description": f"Explain the core theory of {topic}. Link student physical findings with formal academic terms."
                    },
                    "elaborate": {
                        "title": "4. Elaborate (10 Minutes)",
                        "description": f"Apply {topic} to a secondary scenario. Discuss how space systems or civil infrastructure uses it."
                    },
                    "evaluate": {
                        "title": "5. Evaluate (5 Minutes)",
                        "description": f"Administer a 2-question exit ticket about {topic} to evaluate comprehension."
                    }
                },
                "differentiation": {
                    "support": f"Use pre-labeled diagrams and structured sentence-starters for {topic} vocabulary.",
                    "extension": f"Challenge teams to optimize their {topic} models using fewer materials or faster routines."
                }
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        elif "recommended_hardware" in prompt or "assembly_steps" in prompt:
            # Robotics Agent Mock
            hardware = "Micro:bit v2 or basic craft materials"
            env = "MakeCode Blocks / Unplugged"
            code = "// Unplugged algorithm / block instructions"

            g_low = grade.lower()
            if "kinder" in g_low or "elementary" in g_low:
                hardware = "Cardboard gears, string, and tape"
                env = "Unplugged Maker Crafting"
                code = "# Activity: Construct mechanical movements without electronics!"
            elif "high" in g_low:
                hardware = "Arduino Uno, servo motor, jumper wires, breadboard"
                env = "Arduino C++ IDE"
                code = f"// Arduino code for {topic}\nvoid setup() {{\n  pinMode(9, OUTPUT);\n}}\nvoid loop() {{\n  analogWrite(9, 128);\n  delay(500);\n}}"
            else: # Middle School / Default
                hardware = f"Micro:bit v2, USB Cable, and 1x Servo Motor matching {topic}"
                env = "MicroPython (microbit)"
                code = f"from microbit import *\n# Code for {topic}\nwhile True:\n    if button_a.is_pressed():\n        display.scroll('{topic}')"

            mock_response = {
                "activity_name": f"Hands-on {topic} Prototype Build [Mock]",
                "recommended_hardware": hardware,
                "programming_environment": env,
                "code_sample": code,
                "assembly_steps": [
                    f"Set up the layout representing the workspace for {topic}.",
                    "Assemble core structural elements using tape or standard mounts.",
                    "Connect sensors/control items to the microcontroller pins.",
                    "Download code parameters to check system responses."
                ]
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        elif "grading_rubric" in prompt:
            # Assessment Agent Mock
            mock_response = {
                "quiz_title": f"Formative Assessment: {topic} [Mock]",
                "questions": [
                    {
                        "id": 1,
                        "question": f"Which of the following is a primary consideration when evaluating {topic}?",
                        "options": ["System input stability", "Unregulated outputs", "Ignoring variables"],
                        "correct_option": "System input stability"
                    },
                    {
                        "id": 2,
                        "question": f"True or False: The principles of {topic} apply equally to micro and macro engineering builds.",
                        "options": ["True", "False"],
                        "correct_option": "True"
                    }
                ],
                "grading_rubric": [
                    {
                        "criteria": "Conceptual Logic",
                        "beginning": f"Confuses the core mechanics of {topic}.",
                        "developing": f"Explains {topic} but needs guidance on implementation details.",
                        "exemplary": f"Articulates {topic} seamlessly and troubleshooting principles."
                    },
                    {
                        "criteria": "Design/Build Quality",
                        "beginning": "Build is unstable or does not test the concept.",
                        "developing": "Build is functional but has issues with load or software bounds.",
                        "exemplary": "Build is exceptionally stable and demonstrates iterative debugging."
                    }
                ],
                "exit_slip_prompt": f"Summarize how {topic} applies to standard everyday objects."
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        elif "careers" in prompt:
            # Career Agent Mock
            mock_response = {
                "careers": [
                    {
                        "title": f"{topic} Application Specialist",
                        "description": f"Analyzes and builds solutions incorporating {topic} in consumer electronics and green systems.",
                        "median_salary": "$90,000 - $115,000",
                        "key_skills": ["Coding", "System Design", "Iterative Testing"]
                    },
                    {
                        "title": f"Modern {subject} Consultant",
                        "description": f"Helps businesses implement clean tech practices based on the science of {topic}.",
                        "median_salary": "$85,000 - $105,000",
                        "key_skills": ["Technical Writing", "Data Analysis", "Communication"]
                    }
                ],
                "role_model": {
                    "name": "Dr. Ellen Ochoa",
                    "background": "First Hispanic woman in space, former director of the Johnson Space Center, and research engineer.",
                    "quote": "What everyone needs is to search for opportunities and choose what fits their values.",
                    "lesson_connection": f"Dr. Ochoa applied concepts of {topic} to design optical systems for space flight instruments."
                }
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        elif "family_letter_intro" in prompt:
            # Parent Report Agent Mock
            intro_dict = {
                "english": f"This week, your student explored the mechanics of {topic} in their {subject} class.",
                "spanish (español)": f"Esta semana, su estudiante exploró la mecánica de {topic} en su clase de {subject}.",
                "french (français)": f"Cette semaine, votre élève a exploré les mécanismes de {topic} dans sa classe de {subject}.",
                "arabic (العربية)": f"هذا الأسبوع، استكشف طالبك آليات {topic} في فصل {subject}.",
                "chinese (中文)": f"本周，您的学生在{subject}课上探索了{topic}的力学原理。",
                "portuguese (português)": f"Esta semana, seu aluno explorou a mecânica de {topic} na aula de {subject}.",
                "hindi (हिन्दी)": f"इस सप्ताह, आपके छात्र ने अपनी {subject} कक्षा में {topic} के यांत्रिकी का पता लगाया।"
            }

            lang_key = language.lower()
            intro_msg = intro_dict.get(lang_key, f"({language}) This week, your student explored the mechanics of {topic} in their {subject} class.")

            mock_response = {
                "language_processed": language,
                "family_letter_intro": f"{intro_msg} [Mock]",
                "discussion_starters": [
                    f"What is one example of {topic} you noticed during today's science/technology activities?",
                    f"Can you explain the hardware or build model you assembled during the {subject} maker challenge?"
                ],
                "recommended_home_activity": f"Spend 10 minutes checking if there are examples of {topic} in your living room or outside. Share what you find!"
            }
            return json.dumps(mock_response, ensure_ascii=False, indent=2)

        # Catch-all basic mock
        return json.dumps({"status": "success", "message": f"Mock data for {topic}"})
