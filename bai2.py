from mrjob.job import MRJob

class GenreAnalysis(MRJob):
    def mapper_init(self):
        self.movie_genres = {}
        # Đọc file ngay tại thư mục hiện hành
        with open("movies.txt", "r", encoding="latin-1") as f:
            for line in f:
                parts = line.strip().split(", ")
                if len(parts) >= 3:
                    self.movie_genres[parts[0]] = parts[2].split("|")

    def mapper(self, _, line):
        parts = line.strip().split(", ")
        if len(parts) == 4:
            m_id = parts[1]
            try:
                rating = float(parts[2])
                genres = self.movie_genres.get(m_id, [])
                for g in genres:
                    yield g, rating
            except: pass

    def reducer(self, genre, ratings):
        total, count = 0, 0
        for r in ratings:
            total += r
            count += 1
        yield genre, f"Avg: {total/count:.2f} (Total: {count})"

if __name__ == '__main__':
    GenreAnalysis.run()
