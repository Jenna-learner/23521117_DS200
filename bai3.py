from mrjob.job import MRJob
class GenderAnalysis(MRJob):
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
                if len(p) >= 2: self.users[p[0]] = p[1]
    def mapper_init(self): self.load_data()
    def reducer_init(self): self.load_data()
    def mapper(self, _, line):
        parts = line.strip().split(", ")
        if len(parts) == 4:
            u_id, m_id, rat = parts[0], parts[1], float(parts[2])
            gender = self.users.get(u_id)
            if gender: yield m_id, (gender, rat)
    def reducer(self, m_id, values):
        m_t, m_c, f_t, f_c = 0, 0, 0, 0
        for g, r in values:
            if g == 'M': m_t += r; m_c += 1
            else: f_t += r; f_c += 1
        title = self.movie_titles.get(m_id, m_id)
        yield None, f"{title}: Male_Avg: {m_t/m_c if m_c>0 else 0:.2f}, Female_Avg: {f_t/f_c if f_c>0 else 0:.2f}"
if __name__ == '__main__': GenderAnalysis.run()
