from mrjob.job import MRJob
class GenreAnalysis(MRJob):
    def mapper_init(self):
        self.movie_genres = {}
        with open("movies.txt", "r", encoding="latin-1") as f:
            for line in f:
                parts = line.strip().split(", ")
                if len(parts) >= 3: self.movie_genres[parts[0]] = parts[2].split("|")
    def mapper(self, _, line):
        parts = line.strip().split(", ")
        if len(parts) == 4:
            m_id, rating = parts[1], float(parts[2])
            for g in self.movie_genres.get(m_id, []): yield g, rating
    def reducer(self, genre, ratings):
        total, count = 0, 0
        for r in ratings: total += r; count += 1
        yield None, f"{genre}: {total/count:.2f} ({count})"
if __name__ == '__main__': GenreAnalysis.run()
