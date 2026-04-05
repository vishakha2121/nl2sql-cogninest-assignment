

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../backend')))

from app.core.vanna_agent.agent_config import get_agent, create_agent
from app.core.vanna_agent.llm_service import get_llm_service
from app.core.vanna_agent.user_resolver import SimpleUserResolver
from app.core.seeds.qa_pairs import get_qa_pairs


class TestVannaAgent(unittest.TestCase):
    """Test Vanna Agent functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up Vanna agent"""
        cls.agent = get_agent()
    
    def test_agent_initialization(self):
        """Test agent is initialized correctly"""
        self.assertIsNotNone(self.agent)
    
    def test_create_agent_function(self):
        """Test create_agent function works"""
        agent = create_agent()
        self.assertIsNotNone(agent)
    
    def test_llm_service_initialization(self):
        """Test LLM service is initialized"""
        llm_service = get_llm_service()
        self.assertIsNotNone(llm_service)
    
    def test_user_resolver(self):
        """Test user resolver works"""
        resolver = SimpleUserResolver()
        self.assertIsNotNone(resolver)
    
    def test_qa_pairs_exist(self):
        """Test QA pairs are loaded"""
        qa_pairs = get_qa_pairs()
        self.assertGreater(len(qa_pairs), 0)
    
    def test_qa_pairs_have_questions(self):
        """Test QA pairs have questions"""
        qa_pairs = get_qa_pairs()
        for pair in qa_pairs:
            self.assertIn("question", pair)
            self.assertIsNotNone(pair["question"])
    
    def test_qa_pairs_have_sql(self):
        """Test QA pairs have SQL queries"""
        qa_pairs = get_qa_pairs()
        for pair in qa_pairs:
            self.assertIn("sql", pair)
            self.assertIsNotNone(pair["sql"])
    
    def test_agent_memory_exists(self):
        """Test agent has memory"""
        self.assertIsNotNone(self.agent.memory)
    
    def test_agent_send_message(self):
        """Test agent can send message"""
        # This test may be slow as it calls the LLM
        response = self.agent.send_message("How many patients do we have?")
        self.assertIsNotNone(response)
    
    def test_agent_handles_empty_message(self):
        """Test agent handles empty messages"""
        response = self.agent.send_message("")
        self.assertIsNotNone(response)
    
    def test_agent_tool_registry(self):
        """Test agent has tool registry"""
        self.assertIsNotNone(self.agent.tool_registry)
    
    def test_agent_config(self):
        """Test agent configuration"""
        self.assertIsNotNone(self.agent.config)


if __name__ == '__main__':
    unittest.main()