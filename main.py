import os
import requests
from collections import defaultdict
from datetime import datetime

class GitHubRepoAnalyzer:
    def __init__(self, repo_owner, repo_name):
        self.repo_owner = repo_owner
        self.repo_name = repo_name
        self.base_url = f"https://api.github.com/repos/{repo_owner}/{repo_name}"

    def get_repo_info(self):
        response = requests.get(self.base_url)
        return response.json()

    def get_commits(self):
        response = requests.get(f"{self.base_url}/commits")
        return response.json()

    def get_contributors(self):
        response = requests.get(f"{self.base_url}/contributors")
        return response.json()

    def get_issues(self):
        response = requests.get(f"{self.base_url}/issues")
        return response.json()

    def get_pull_requests(self):
        response = requests.get(f"{self.base_url}/pulls")
        return response.json()

    def get_stats(self):
        response = requests.get(f"{self.base_url}/stats/contributors")
        return response.json()

    def get_commit_activity(self):
        response = requests.get(f"{self.base_url}/stats/commit_activity")
        return response.json()

    def get_code_frequency(self):
        response = requests.get(f"{self.base_url}/stats/code_frequency")
        return response.json()

    def get_participation(self):
        response = requests.get(f"{self.base_url}/stats/participation")
        return response.json()

    def get_punch_card(self):
        response = requests.get(f"{self.base_url}/stats/punch_card")
        return response.json()

def main():
    repo_owner = "facebook"
    repo_name = "react"
    analyzer = GitHubRepoAnalyzer(repo_owner, repo_name)
    print("Repo Info:")
    print(analyzer.get_repo_info())
    print("\nCommits:")
    print(analyzer.get_commits())
    print("\nContributors:")
    print(analyzer.get_contributors())
    print("\nIssues:")
    print(analyzer.get_issues())
    print("\nPull Requests:")
    print(analyzer.get_pull_requests())
    print("\nStats:")
    print(analyzer.get_stats())
    print("\nCommit Activity:")
    print(analyzer.get_commit_activity())
    print("\nCode Frequency:")
    print(analyzer.get_code_frequency())
    print("\nParticipation:")
    print(analyzer.get_participation())
    print("\nPunch Card:")
    print(analyzer.get_punch_card())

if __name__ == "__main__":
    main()