import os
from configparser import ConfigParser

class Config:
    def __init__(self, config_file=None):
        if config_file is None:
            config_file = os.path.join(os.path.dirname(__file__), "uiconfigfile.ini")
            
        self.config = ConfigParser()
        self.config.read(config_file)

    
    def get_llm_options(self):
        return [x.strip() for x in self.config.get(section="DEFAULT", option="LLM_OPTIONS").split(",")]

    def get_usecase_options(self):
        return [x.strip() for x in self.config.get(section="DEFAULT", option="USECASE_OPTIONS").split(",")]

    def get_ollama_model_options(self):
        return [x.strip() for x in self.config.get(section="DEFAULT", option="OLLAMA_MODEL_OPTIONS").split(",")]

    def get_groq_model_options(self):
        return [x.strip() for x in self.config.get(section="DEFAULT", option="GROQ_MODEL_OPTIONS").split(",")]
        
    def get_page_title(self):
        return self.config.get(section="DEFAULT", option="PAGE_TITLE")
        