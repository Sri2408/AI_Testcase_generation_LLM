import os
import google.generativeai as genai
import logging
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger()

# Load your API Key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini API client
genai.configure(api_key=api_key)

# Initialize model (text-only model)
model = genai.GenerativeModel(model_name="gemini-1.5-pro")  # using the latest available model

# Define Folders
FEATURES_DIR = "features"
PAGES_DIR = "lib/pages"
STEPS_DIR = "steps"

# Ensure folders exist
for directory in [FEATURES_DIR, PAGES_DIR, STEPS_DIR]:
    os.makedirs(directory, exist_ok=True)

# Read input prompt from text file
input_file = "input.txt"

if os.path.exists(input_file):
    with open(input_file, "r", encoding="utf-8") as f:
        prompt = f.read().strip()  # Read and clean any extra whitespace from the input
        
    # Split content based on each feature (assuming features are separated by double newlines)
    features = prompt.split("\n\n")

    # Process each feature separately
    for feature in features:
        # Split feature into title and description
        feature_lines = feature.splitlines()
        feature_title = feature_lines[0].strip()
        feature_description = " ".join(feature_lines[1:]).strip()

        # Create the prompt for Gemini (for each feature)
        full_prompt = f"""
        You are an expert automation engineer in python playwright and pytest bdd. 
        Given the following requirement:
        '{feature_description}'

        Generate the following:
        1. Gherkin Feature File (.feature)
        2. Playwright Page Object (Python class)
        3. pytest-bdd Step Definition file.

        Be concise, correct, and clean Python code.

        **Instructions for Structure**:
        - **Locators**: Should be placed in a separate class called `_LOCATORS`.
        - **Functions**: Should be placed in separate classes like `HomePage`, `LoginPage`, etc.
        - **Assertions**: Should be included in the step definition file.
        - **Classes**:
            - In the Playwright Page Object, use a class for the page, for example, `HomePage`, `LoginPage`, etc.
            - Create a separate class for locators, such as `_LOCATORS`, and define all locators in that class.
            - Define page functions like `wait_for_home_page_to_load` in the corresponding page class (e.g., `HomePage`).

        Please structure the files as follows:
        1. **Feature File**: The usual Gherkin syntax.
        2. **Page Object**: A Python class with:
            - Locators in a class `_LOCATORS`.
            - Page functions like `wait_for_home_page_to_load` in the main page class (e.g., `HomePage`).
        3. **Step Definitions**: Use assertions inside the step definition functions, for example, `assert <condition>` inside `@then` decorators.

        Return your answer in 3 clear sections:
        - [Feature File]
        - [Page Object]
        - [Step Definitions]
        """

# Send the prompt to Gemini API
        # Call the model to generate content based on the prompt
        try:
            response = model.generate_content(full_prompt)
            content = response.text

            # Parse and save the generated content into appropriate files
            if "[Feature File]" in content and "[Page Object]" in content and "[Step Definitions]" in content:
                feature_text = content.split("[Feature File]")[1].split("[Page Object]")[0].strip()
                page_object_text = content.split("[Page Object]")[1].split("[Step Definitions]")[0].strip()
                step_definition_text = content.split("[Step Definitions]")[1].strip()

                # Save the output to files
                feature_filename = f"features/{feature_title.split()[0].lower()}.feature"
                page_filename = f"lib/pages/{feature_title.split()[0].capitalize()}Page.py"
                step_filename = f"steps/{feature_title.split()[0].lower()}_steps.py"

                with open(feature_filename, "w", encoding="utf-8") as f:
                    f.write(feature_text)
                with open(page_filename, "w", encoding="utf-8") as f:
                    f.write(page_object_text)
                with open(step_filename, "w", encoding="utf-8") as f:
                    f.write(step_definition_text)

                logger.info(f"✅ Generated files for {feature_title}: \n- {feature_filename}\n- {page_filename}\n- {step_filename}")
            else:
                logger.error(f"❌ Could not parse the AI response properly for {feature_title}. Try again.")
        except Exception as e:
            logger.error(f"❌ An error occurred: {str(e)}")
else:
    logger.error("❌ Error: input.txt file not found. Please provide the test idea/requirement in 'input.txt'.")
    exit(1)