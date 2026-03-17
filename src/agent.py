import os
import openai
from github import Github
import asyncio
from typing import List, Dict

class CodeReviewAgent:
    def __init__(self, github_token: str, openai_key: str):
        self.github = Github(github_token)
        self.openai_key = openai_key
        openai.api_key = openai_key
        
    async def review_pull_request(self, repo_name: str, pr_number: int):
        """Review a pull request and provide feedback"""
        repo = self.github.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        # Get changed files
        files = pr.get_files()
        reviews = []
        
        for file in files:
            if file.filename.endswith(('.py', '.js', '.ts', '.jsx', '.tsx')):
                # Get file content
                content = repo.get_contents(file.filename, ref=pr.head.sha).decoded_content.decode()
                
                # Analyze with AI
                review = await self.analyze_code(content, file.filename)
                reviews.append(review)
        
        # Post review comments
        await self.post_review_comments(pr, reviews)
        
    async def analyze_code(self, code: str, filename: str) -> Dict:
        """Use AI to analyze code and provide suggestions"""
        prompt = f"""
        Review this {filename} code for:
        1. Potential bugs
        2. Performance issues
        3. Security vulnerabilities
        4. Best practices violations
        5. Documentation needs
        
        Code:
        {code}
        
        Provide specific, actionable feedback.
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert code reviewer."},
                {"role": "user", "content": prompt}
            ]
        )
        
        return {
            "filename": filename,
            "review": response.choices[0].message.content
        }
    
    async def post_review_comments(self, pr, reviews: List[Dict]):
        """Post review comments to the PR"""
        for review in reviews:
            pr.create_issue_comment(
                f"## 🤖 AI Review for {review['filename']}\n\n{review['review']}"
            )
