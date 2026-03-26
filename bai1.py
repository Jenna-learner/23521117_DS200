from mrjob.job import MRJob

class MovieRatingAvg(MRJob):
    def load_titles(self):
        self.movie_titles = {}
        with open("movies.txt", "r", encoding="latin-1") as f:
            for line in f:
                parts = line.strip().split(", ")
                if len(parts) >= 2: self.movie_titles[parts[0]] = parts[1]

    def mapper_init(self): self.load_titles()
    def reducer_init(self): 
        self.load_titles()
        self.maxRating, self.maxMovie = -1, ""

    def mapper(self, _, line):
        parts = line.strip().split(", ")
        if len(parts) == 4: yield parts[1], float(parts[2])

    def reducer(self, movie_id, ratings):
        total, count = 0, 0
        for r in ratings:
            total += r; count += 1
        avg = total / count
        title = self.movie_titles.get(movie_id, f"ID: {movie_id}")
        yield None, f"{title} AverageRating: {avg:.2f} (TotalRatings: {count})"
        if count >= 5 and avg > self.maxRating:
            self.maxRating, self.maxMovie = avg, title

    def reducer_final(self):
        if self.maxMovie:
            yield None, f"\n{self.maxMovie} is the highest rated movie with an average rating of {self.maxRating:.1f} among movies with at least 5 ratings."

if __name__ == '__main__': MovieRatingAvg.run()
