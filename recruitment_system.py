# Multi-Agent Recruitment System

class RecruitmentAgent:
    def __init__(self, name):
        self.name = name
        self.candidates = []

    def add_candidate(self, candidate):
        self.candidates.append(candidate)

    def find_candidates(self, criteria):
        suitable_candidates = [c for c in self.candidates if all(c.get(k) == v for k, v in criteria.items())]
        return suitable_candidates

class Candidate:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills

    def get(self, key):
        return self.skills.get(key)

# Example Usage:

if __name__ == '__main__':
    agent = RecruitmentAgent('Agent007')
    candidate_1 = Candidate('Alice', {'python': True, 'java': False})
    candidate_2 = Candidate('Bob', {'python': True, 'java': True})
    agent.add_candidate(candidate_1)
    agent.add_candidate(candidate_2)

    criteria = {'python': True}
    found_candidates = agent.find_candidates(criteria)
    for candidate in found_candidates:
        print(f'Found candidate: {candidate.name}')