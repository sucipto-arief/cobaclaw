from crewai import Task


class MarketingTasks:
    def strategy_task(self, agent, product_name, niche):
        return Task(
            description=(
                f"Analyze the market for {product_name}. "
                f"Identify key trends, competitor strategies, and define a highly "
                f"targeted audience for the niche: {niche}. "
                f"Develop a comprehensive marketing strategy with clear objectives."
            ),
            agent=agent,
            expected_output=(
                "A detailed marketing strategy document including market analysis, "
                "competitor overview, target audience definition, and actionable "
                "marketing objectives."
            ),
        )

    def content_creation_task(self, agent, product_name):
        return Task(
            description=(
                f"Based on the strategy, create engaging marketing content for "
                f"{product_name}. This should include a compelling brand narrative, "
                f"social media copy, and blog post drafts that resonate with the "
                f"target audience."
            ),
            agent=agent,
            expected_output=(
                "A set of marketing content pieces including a brand story, "
                "social media posts, and blog post drafts ready for review."
            ),
        )

    def editing_task(self, agent):
        return Task(
            description=(
                "Review and optimize all marketing content for SEO, readability, "
                "and brand voice consistency. Ensure the content is polished, "
                "error-free, and aligned with the marketing strategy."
            ),
            agent=agent,
            expected_output=(
                "Fully edited and SEO-optimized marketing content with consistent "
                "brand voice across all pieces."
            ),
        )

    def sales_conversion_task(self, agent, product_name, niche):
        return Task(
            description=(
                f"Using the optimized content, craft high-converting sales copy "
                f"for {product_name} targeting {niche}. Focus on persuasive "
                f"language, clear calls-to-action, and conversion-driven messaging "
                f"designed to maximize purchases and drive action."
            ),
            agent=agent,
            expected_output=(
                "High-converting sales copy including landing page content, "
                "email sequences, and ad copy with strong calls-to-action."
            ),
        )
