from crewai import Task
from src.agents.marketing_agents import MarketingAgents

class MarketingTasks:
    def __init__(self):
        self.agents = MarketingAgents()

    def market_research_task(self):
        return Task(
            description="Analyze market trends, competitor behavior, and define a highly targeted audience for the specific niche",
            agent=self.agents.lead_strategist_agent(),
            expected_output="A comprehensive market analysis report including target audience definition, market trends, and competitor insights"
        )

    def content_creation_task(self):
        return Task(
            description="Create engaging marketing copy based on the strategist's directions",
            agent=self.agents.content_creator_agent(),
            expected_output="Well-crafted marketing copy that engages the target audience and aligns with market research findings"
        )

    def seo_editing_task(self):
        return Task(
            description="Review and optimize the content for SEO and brand voice consistency",
            agent=self.agents.seo_editor_agent(),
            expected_output="SEO-optimized marketing copy that maintains brand voice and incorporates relevant keywords"
        )

    def sales_copy_task(self):
        return Task(
            description="Craft high-converting sales copy designed to maximize purchases and drive action for the specific niche",
            agent=self.agents.sales_conversion_expert(),
            expected_output="High-conversion sales copy that drives action and maximizes purchases from the target audience"
        )