from mrjob.job import MRJob
class AgeAnalysis(MRJob):
    def load_data(self):
        self.movie_titles = {}
        with open("movies.txt", "r", encoding="latin-1") as f:
            for line in f:
                p = line.strip().split(", ")
                if len(p) >= 2: self.movie_titles[p[0]] = p[1]
        self.users = {}
        with open("users.txt", "r") as f:
            for line in f:
                p = line.strip().split(", ")
                if len(p) >= 3: self.users[p[0]] = int(p[2])
    def mapper_init(self): self.load_data()
    def reducer_init(self): self.load_data()
    def mapper(self, _, line):
        parts = line.strip().split(", ")
        if len(parts) == 4:
            u_id, m_id, rat = parts[0], parts[1], float(parts[2])
            age = self.users.get(u_id)
            if age is not None: yield m_id, (age, rat)
    def reducer(self, m_id, values):
        groups = {"0-18": [0,0], "18-35": [0,0], "35-50": [0,0], "50+": [0,0]}
        for age, rat in values:
            lbl = "50+"
            if age < 18: lbl = "0-18"
            elif age <= 35: lbl = "18-35"
            elif age <= 50: lbl = "35-50"
            groups[lbl][0] += rat; groups[lbl][1] += 1
        res = [f"{k}: {v[0]/v[1] if v[1]>0 else 0:.2f}" for k, v in groups.items()]
        yield None, f"{self.movie_titles.get(m_id, m_id)}: {res}"
if __name__ == '__main__': AgeAnalysis.run()
