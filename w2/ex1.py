import random
import numpy as np

class ScoreAnalyzer:
    def __init__(self, n=20):
        np.random.seed(42)
        self.scores = np.random.randint(0, 101, n)

    def get_passed_scores(self):
        return self.scores[self.scores >= 60]
    
    def get_grade_labels(self):
        gr = [
            self.scores >= 90,
            self.scores >= 80,
            self.scores >= 70,
            self.scores >= 60
        ]
        grade = ["A", "B", "C", "D"]
        return np.select(gr, grade, default="F")

    def get_statistics(self):
        passscore = self.get_passed_scores()
        
        if len(passscore) == 0:
            return 0, 0, 0.0
        else :
            count = len(passscore)
            sum = np.sum(passscore)
            aver = np.mean(passscore)
            return count, sum, aver

    def get_top3_scores(self):
        return np.sort(self.scores)[-3:][::-1]

    def normalize_scores(self):
        min = np.min(self.scores)
        max = np.max(self.scores)
        
        normal = (self.scores - min) / (max - min)
        return normal

    def run(self):
        print(f"All scores: {self.scores}\n")

        passed = self.get_passed_scores()
        print(f"Passed scores : {passed}\n")

        grade = self.get_grade_labels()
        print(f"Grade labels: {grade}\n")

        count, sum, avg = self.get_statistics()
        print(f"Passed Count: {count}\n")
        print(f"Passed Sum: {sum}\n")
        print(f"Passed Average: {avg:.2f}\n")

        t3 = self.get_top3_scores()
        print(f"Top 3 scores: {t3}\n")

        normalize = self.normalize_scores()
        print(f"Normalized scores:\n{np.round(normalize, 2)}")

analyzer = ScoreAnalyzer(20)
analyzer.run()