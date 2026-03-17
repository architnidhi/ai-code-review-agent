import os
from agent import CodeReviewAgent
import asyncio

async def main():
    github_token = os.getenv('GITHUB_TOKEN')
    openai_key = os.getenv('OPENAI_API_KEY')
    
    # Get PR information from GitHub Actions environment
    repo_name = os.getenv('GITHUB_REPOSITORY')
    pr_number = os.getenv('PR_NUMBER')
    
    agent = CodeReviewAgent(github_token, openai_key)
    await agent.review_pull_request(repo_name, int(pr_number))

if __name__ == "__main__":
    asyncio.run(main())
