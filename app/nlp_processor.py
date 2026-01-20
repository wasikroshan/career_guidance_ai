import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class NLPProcessor:
    """Process natural language queries for career guidance"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.intent_patterns = self._load_intent_patterns()
        self.career_keywords = self._load_career_keywords()
    
    def _load_intent_patterns(self):
        """Define patterns for intent detection"""
        return {
            'career_recommendation': [
                r'which career',
                r'what career',
                r'suggest.*career',
                r'recommend.*career',
                r'best career for me',
                r'career suits',
                r'career options'
            ],
            'skill_query': [
                r'what skills',
                r'skills needed',
                r'skills required',
                r'learn for',
                r'what should i learn',
                r'skills for'
            ],
            'roadmap_query': [
                r'how to become',
                r'path to',
                r'steps to',
                r'roadmap',
                r'learning path',
                r'how do i become'
            ],
            'comparison': [
                r'difference between',
                r'compare',
                r'vs',
                r'better.*or',
                r'which is better'
            ],
            'salary_query': [
                r'salary',
                r'pay',
                r'earning',
                r'compensation',
                r'how much.*earn'
            ],
            'job_outlook': [
                r'future of',
                r'scope of',
                r'growth',
                r'demand for',
                r'job market'
            ]
        }
    
    def _load_career_keywords(self):
        """Keywords mapped to career domains"""
        return {
            'software': 'Information Technology',
            'developer': 'Information Technology',
            'programming': 'Information Technology',
            'coding': 'Information Technology',
            'data science': 'Data Science & AI',
            'machine learning': 'Data Science & AI',
            'ai': 'Data Science & AI',
            'artificial intelligence': 'Data Science & AI',
            'electronics': 'Core Engineering',
            'embedded': 'Core Engineering',
            'vlsi': 'Core Engineering',
            'security': 'Information Security',
            'cybersecurity': 'Information Security',
            'hacking': 'Information Security',
            'management': 'Management',
            'product manager': 'Management',
            'business': 'Management'
        }
    
    def process_query(self, query):
        """
        Process a natural language query and extract intent and entities
        
        Args:
            query: User's natural language question
            
        Returns:
            dict with intent, entities, and processed query
        """
        query_lower = query.lower()
        
        # Detect intent
        intent = self._detect_intent(query_lower)
        
        # Extract entities (career domains, skills mentioned)
        entities = self._extract_entities(query_lower)
        
        # Extract keywords
        keywords = self._extract_keywords(query)
        
        return {
            'original_query': query,
            'intent': intent,
            'entities': entities,
            'keywords': keywords,
            'processed': True
        }
    
    def _detect_intent(self, query):
        """Detect the intent of the query"""
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query):
                    return intent
        return 'general_query'
    
    def _extract_entities(self, query):
        """Extract career-related entities from query"""
        entities = {
            'domains': [],
            'skills': [],
            'roles': []
        }
        
        # Check for career keywords
        for keyword, domain in self.career_keywords.items():
            if keyword in query:
                if domain not in entities['domains']:
                    entities['domains'].append(domain)
        
        # Check for common skill mentions
        common_skills = ['python', 'java', 'sql', 'excel', 'communication', 
                         'leadership', 'programming', 'analysis']
        for skill in common_skills:
            if skill in query:
                entities['skills'].append(skill)
        
        return entities
    
    def _extract_keywords(self, query):
        """Extract meaningful keywords from query"""
        # Tokenize
        tokens = word_tokenize(query.lower())
        
        # Remove stopwords and short words
        keywords = [
            word for word in tokens 
            if word not in self.stop_words 
            and len(word) > 2 
            and word.isalpha()
        ]
        
        return keywords
    
    def generate_response(self, processed_query, recommendation_engine):
        """Generate a response based on processed query"""
        intent = processed_query['intent']
        entities = processed_query['entities']
        
        if intent == 'career_recommendation':
            return self._handle_career_recommendation(entities, recommendation_engine)
        elif intent == 'skill_query':
            return self._handle_skill_query(entities, recommendation_engine)
        elif intent == 'roadmap_query':
            return self._handle_roadmap_query(entities, recommendation_engine)
        elif intent == 'salary_query':
            return self._handle_salary_query(entities, recommendation_engine)
        elif intent == 'job_outlook':
            return self._handle_outlook_query(entities, recommendation_engine)
        else:
            return self._handle_general_query(processed_query)
    
    def _handle_career_recommendation(self, entities, engine):
        """Handle career recommendation queries"""
        if entities['domains']:
            careers = engine.get_careers_by_domain(entities['domains'][0])
            if careers:
                career_list = [c['title'] for c in careers]
                return {
                    'response_type': 'career_list',
                    'message': f"Here are careers in {entities['domains'][0]}:",
                    'data': career_list
                }
        
        return {
            'response_type': 'prompt',
            'message': "I can help you find the right career! Please complete the assessment or tell me about your skills and interests."
        }
    
    def _handle_skill_query(self, entities, engine):
        """Handle skill-related queries"""
        if entities['domains']:
            careers = engine.get_careers_by_domain(entities['domains'][0])
            if careers:
                all_skills = []
                for career in careers:
                    all_skills.extend(career['required_skills']['technical'])
                unique_skills = list(set(all_skills))
                return {
                    'response_type': 'skill_list',
                    'message': f"Key skills for {entities['domains'][0]}:",
                    'data': unique_skills
                }
        
        return {
            'response_type': 'prompt',
            'message': "Please specify which career or domain you want to know the skills for."
        }
    
    def _handle_roadmap_query(self, entities, engine):
        """Handle learning roadmap queries"""
        if entities['domains']:
            careers = engine.get_careers_by_domain(entities['domains'][0])
            if careers and careers[0].get('learning_path'):
                return {
                    'response_type': 'roadmap',
                    'message': f"Learning path for {careers[0]['title']}:",
                    'data': careers[0]['learning_path']
                }
        
        return {
            'response_type': 'prompt',
            'message': "Please specify which career path you want a roadmap for."
        }
    
    def _handle_salary_query(self, entities, engine):
        """Handle salary queries"""
        if entities['domains']:
            careers = engine.get_careers_by_domain(entities['domains'][0])
            if careers:
                salary_info = [{c['title']: c['salary_range']} for c in careers]
                return {
                    'response_type': 'salary_info',
                    'message': f"Salary ranges in {entities['domains'][0]}:",
                    'data': salary_info
                }
        
        return {
            'response_type': 'prompt',
            'message': "Please specify which career you want salary information for."
        }
    
    def _handle_outlook_query(self, entities, engine):
        """Handle job outlook queries"""
        if entities['domains']:
            careers = engine.get_careers_by_domain(entities['domains'][0])
            if careers:
                outlook_info = [{c['title']: c['growth_outlook']} for c in careers]
                return {
                    'response_type': 'outlook_info',
                    'message': f"Growth outlook for {entities['domains'][0]}:",
                    'data': outlook_info
                }
        
        return {
            'response_type': 'prompt',
            'message': "Please specify which field you want to know the outlook for."
        }
    
    def _handle_general_query(self, processed_query):
        """Handle general queries"""
        return {
            'response_type': 'general',
            'message': "I can help you with career recommendations, skill requirements, learning roadmaps, and more. Try asking something like 'What skills do I need for data science?' or 'How do I become a software developer?'"
        }