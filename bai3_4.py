from mrjob.job import MRJob

class UserAnalysis(MRJob):
    def mapper_init(self):
        self.users = {}
        with open("users.txt", "r", encoding="latin-1") as f:
            for line in f:
                p = line.strip().split(", ")
                if len(p) >= 3:
                    self.users[p[0]] = (p[1], int(p[2]))

    def mapper(self, _, line):
        p = line.strip().split(", ")
        if len(p) == 4:
            u_id, m_id, rat = p[0], p[1], float(p[2])
            gender, age = self.users.get(u_id, (None, None))
            if gender:
                yield m_id, (gender, age, rat)

    def reducer(self, m_id, values):
        m_sum, m_cnt, f_sum, f_cnt = 0, 0, 0, 0
        ages = {"0-18": [0,0], "18-35": [0,0], "35-50": [0,0], "50+": [0,0]}
        for g, a, r in values:
            if g == 'M': m_sum += r; m_cnt += 1
            else: f_sum += r; f_cnt += 1
            label = "50+"
            if a < 18: label = "0-18"
            elif a <= 35: label = "18-35"
            elif a <= 50: label = "35-50"
            ages[label][0] += r; ages[label][1] += 1
        res3 = f"M_Avg: {m_sum/m_cnt if m_cnt>0 else 0:.2f}, F_Avg: {f_sum/f_cnt if f_cnt>0 else 0:.2f}"
        res4 = [f"{k}: {v[0]/v[1] if v[1]>0 else 0:.1f}" for k, v in ages.items()]
        yield m_id, f"{res3} | {res4}"

if __name__ == '__main__':
    UserAnalysis.run()
