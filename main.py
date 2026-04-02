from crewai import Crew, Process
from src.agents.marketing_agents import MarketingAgents
from src.tasks.marketing_tasks import MarketingTasks

def main():
    # Instantiate agents and tasks
    agents = MarketingAgents()
    tasks = MarketingTasks()
    
    # Create all four tasks
    market_research_task = tasks.market_research_task()
    content_creation_task = tasks.content_creation_task()
    seo_editing_task = tasks.seo_editing_task()
    sales_copy_task = tasks.sales_copy_task()
    
    # Create crew with sequential process
    crew = Crew(
        agents=[
            agents.lead_strategist_agent(),
            agents.content_creator_agent(),
            agents.seo_editor_agent(),
            agents.sales_conversion_expert()
        ],
        tasks=[
            market_research_task,
            content_creation_task,
            seo_editing_task,
            sales_copy_task
        ],
        process=Process.sequential,
        verbose=True
    )
    
    # Execute the crew
    result = crew.kickoff()
    
    # Write output to file
    with open('marketing_campaign_output.md', 'w') as f:
        f.write(str(result))
    
    print("Marketing campaign generated successfully! Output saved to marketing_campaign_output.md")

if __name__ == "__main__":
    main()