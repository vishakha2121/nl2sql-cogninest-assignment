from app.core.vanna_agent.agent_config import get_agent
from app.core.seeds.qa_pairs import get_qa_pairs
from app.utils.logger import logger

def seed_agent_memory():
    """Seed the agent memory with Q&A pairs"""
    
    agent = get_agent()
    qa_pairs = get_qa_pairs()
    
    success_count = 0
    
    for pair in qa_pairs:
        try:
            # Store in agent memory
            agent.memory.add_memory(
                question=pair["question"],
                sql_query=pair["sql"]
            )
            success_count += 1
            logger.info(f"Seeded: {pair['question']}")
        except Exception as e:
            logger.error(f"Failed to seed: {pair['question']} - {str(e)}")
    
    logger.info(f"✅ Seeded {success_count}/{len(qa_pairs)} Q&A pairs to agent memory")
    return success_count

if __name__ == "__main__":
    seed_agent_memory()