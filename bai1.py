from mrjob.job import MRJob
from mrjob.step import MRStep

class MovieRatingAvg(MRJob):
    def steps(self):
        return [
            MRStep(mapper=self.mapper, reducer=self.reducer),
            MRStep(reducer=self.final_reducer)
        ]

    def mapper(self, _, line):
        # Tách bằng dấu phẩy và dấu cách ", "
        parts = line.strip().split(", ")
        if len(parts) == 4:
            yield parts[1], float(parts[2])

    def reducer(self, movie_id, ratings):
        total, count = 0, 0
        for r in ratings:
            total += r
            count += 1
        yield None, (total / count, count, movie_id)

    def final_reducer(self, _, values):
        max_rating = -1
        max_movie = ""
        results = list(values)
        for avg, count, m_id in results:
            yield None, f"Movie {m_id} Average rating: {avg:.1f} (Total ratings: {count})"
            if count >= 5 and avg > max_rating:
                max_rating = avg
                max_movie = m_id
        if max_movie:
            yield None, f"{max_movie} is the highest rated movie with an average rating of {max_rating:.1f} among movies with at least 5 ratings."

if __name__ == '__main__':
    MovieRatingAvg.run()
