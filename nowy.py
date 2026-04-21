class StudentsGrades:
    def __init__(self, scores):
        self.scores = scores

    def get_by_index(self, index):
        return self.scores[index]

    def count(self):
        return len(self.scores)
    def get_grade(self, index):
        score = self.get_by_index(index)

        if score >=90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return  "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    def find(self, target_score):
        found_indexes = []
        for i in range(len(self.scores)):
            if self.scores[i] == target_score:
                found_indexes.append(i)
            return found_indexes


    def get_sorted(self):
        scores = list(self.scores)
        n = len(scores)
        for i in range(n):
            for j in range(n-1):
                scores[j], scores[j+1]= scores[j+1], scores[j]
            return scores

    def main():
    if __name__ == '__main__':
            main()