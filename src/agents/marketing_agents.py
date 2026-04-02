from crewai import Agent

class MarketingAgents:
    def lead_strategist_agent(self):
        return Agent(
            role='Lead Marketing Strategist',
            goal='Analyze market trends, competitor behavior, and define a highly targeted audience for the specific niche',
            verbose=True,
            allow_delegation=False
        )

    def content_creator_agent(self):
        return Agent(
            role='Expert Content Creator',
            goal='Create engaging marketing copy based on the strategist\'s directions',
            verbose=True,
            allow_delegation=False
        )

    def seo_editor_agent(self):
        return Agent(
            role='SEO and Copy Editor',
            goal='Review and optimize the content for SEO and brand voice consistency',
            verbose=True,
            allow_delegation=False
        )

    def sales_conversion_expert(self):
        return Agent(
            role='Direct Response Copywriter',
            goal='Craft high-converting sales copy designed to maximize purchases and drive action for the specific niche',
            verbose=True,
            allow_delegation=False
        )
