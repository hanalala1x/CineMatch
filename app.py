
from flask import Flask, render_template, request, session, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "cinematch_secret_key"
# Database Setup

def create_database():
    connection = sqlite3.connect("cinematch.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS ratings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_title TEXT,
            user_id TEXT,
            rating INTEGER,
            UNIQUE(movie_title, user_id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_title TEXT,
            user_id TEXT,
            review TEXT,
            reviewer_name TEXT
        )
    """)

    columns = [column[1] for column in connection.execute(
        "PRAGMA table_info(reviews)"
    ).fetchall()]

    if "reviewer_name" not in columns:
        connection.execute(
            "ALTER TABLE reviews ADD COLUMN reviewer_name TEXT"
        )

    connection.commit()
    connection.close()


create_database()


movies = [
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": "8.7",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"
    },
    {
        "title": "The Dark Knight",
        "genre": "Action",
        "rating": "9.0",
        "year": 2008,
        "poster": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg"
    },
    {
        "title": "Titanic",
        "genre": "Romance",
        "rating": "7.9",
        "year": 1997,
        "poster": "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"
    },
    {
        "title": "The Conjuring",
        "genre": "Horror",
        "rating": "7.5",
        "year": 2013,
        "poster": "https://image.tmdb.org/t/p/w500/wVYREutTvI2tmxr6ujrHT704wGF.jpg"
    },
    {
        "title": "Joker",
        "genre": "Thriller",
        "rating": "8.3",
        "year": 2019,
        "poster": "https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg"
    },
    {
        "title": "The Hangover",
        "genre": "Comedy",
        "rating": "7.7",
        "year": 2009,
        "poster": "https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg"
    },
    {
        "title": "Avengers: Endgame",
        "genre": "Action",
        "rating": "8.4",
        "year": 2019,
        "poster": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg"
    },
    {
        "title": "La La Land",
        "genre": "Romance",
        "rating": "8.0",
        "year": 2016,
        "poster": "https://image.tmdb.org/t/p/w500/uDO8zWDhfWwoFdKS4fzkUJt0Rf0.jpg"
    },
    {
        "title": "It",
        "genre": "Horror",
        "rating": "7.3",
        "year": 2017,
        "poster": "https://image.tmdb.org/t/p/w500/9E2y5Q7WlCVNEhP5GiVTjhEhx1o.jpg"
    },
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "rating": "8.8",
        "year": 2010,
        "poster": "https://image.tmdb.org/t/p/w500/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg"
    },
    {
        "title": "Knives Out",
        "genre": "Thriller",
        "rating": "7.9",
        "year": 2019,
        "poster": "https://image.tmdb.org/t/p/w500/pThyQovXQrw2m0s9x82twj48Jq4.jpg"
    },
    {
        "title": "The Super Mario Bros. Movie",
        "genre": "Animation",
        "rating": "7.0",
        "year": 2023,
        "poster": "https://image.tmdb.org/t/p/w500/qNBAXBIQlnOThrVvA6mA2B5ggV6.jpg"
    },
    {
        "title": "Avatar",
        "genre": "Sci-Fi",
        "rating": "7.9",
        "year": 2009,
        "poster": "https://image.tmdb.org/t/p/w500/kyeqWdyUXW608qlYkRqosgbbJyK.jpg"
    },
    {
        "title": "The Matrix",
        "genre": "Sci-Fi",
        "rating": "8.7",
        "year": 1999,
        "poster": "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg"
    },
    {
        "title": "Dune: Part Two",
        "genre": "Sci-Fi",
        "rating": "8.5",
        "year": 2024,
        "poster": "https://image.tmdb.org/t/p/w500/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg"
    },
    {
        "title": "Guardians of the Galaxy",
        "genre": "Action",
        "rating": "8.0",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/r7vmZjiyZw9rpJMQJdXpjgiCOk9.jpg"
    },
    {
        "title": "John Wick",
        "genre": "Action",
        "rating": "7.4",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg"
    },
    {
        "title": "Spider-Man: No Way Home",
        "genre": "Action",
        "rating": "8.2",
        "year": 2021,
        "poster": "https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg"
    },
    {
        "title": "Top Gun: Maverick",
        "genre": "Action",
        "rating": "8.2",
        "year": 2022,
        "poster": "https://image.tmdb.org/t/p/w500/62HCnUTziyWcpDaBO2i1DX17ljH.jpg"
    },
    {
        "title": "The Notebook",
        "genre": "Romance",
        "rating": "7.8",
        "year": 2004,
        "poster": "https://image.tmdb.org/t/p/original/lfA4GW15zJd7Xn4pWkFMyMUDOyi.jpg"
    },
    {
        "title": "Pride & Prejudice",
        "genre": "Romance",
        "rating": "7.8",
        "year": 2005,
        "poster": "https://image.tmdb.org/t/p/w500/sGjIvtVvTlWnia2zfJfHz81pZ9Q.jpg"
    },
    {
        "title": "Me Before You",
        "genre": "Romance",
        "rating": "7.4",
        "year": 2016,
        "poster": "https://image.tmdb.org/t/p/w500/Ia3dzj5LnCj1ZBdlVeJrbKJQxG.jpg"
    },
    {
        "title": "The Fault in Our Stars",
        "genre": "Romance",
        "rating": "7.7",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/ep7dF4QR4Mm39LI958V0XbwE0hK.jpg"
    },
    {
        "title": "A Quiet Place",
        "genre": "Horror",
        "rating": "7.5",
        "year": 2018,
        "poster": "https://image.tmdb.org/t/p/w500/nAU74GmpUk7t5iklEp3bufwDq4n.jpg"
    },
    {
        "title": "The Nun",
        "genre": "Horror",
        "rating": "5.3",
        "year": 2018,
        "poster": "https://image.tmdb.org/t/p/w500/sFC1ElvoKGdHJIWRpNB3xWJ9lJA.jpg"
    },
    {
        "title": "Annabelle",
        "genre": "Horror",
        "rating": "5.4",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/yLsuU2P2SpDYFwtZQ7dtfVAf6TE.jpg"
    },
    {
        "title": "Smile",
        "genre": "Horror",
        "rating": "6.5",
        "year": 2022,
        "poster": "https://image.tmdb.org/t/p/w500/aPqcQwu4VGEewPhagWNncDbJ9Xp.jpg"
    },
    {
        "title": "Shutter Island",
        "genre": "Thriller",
        "rating": "8.2",
        "year": 2010,
        "poster": "https://image.tmdb.org/t/p/w500/4GDy0PHYX3VRXUtwK5ysFbg3kEx.jpg"
    },
    {
        "title": "Gone Girl",
        "genre": "Thriller",
        "rating": "8.1",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/ts996lKsxvjkO2yiYG0ht4qAicO.jpg"
    },
    {
        "title": "The Silence of the Lambs",
        "genre": "Thriller",
        "rating": "8.6",
        "year": 1991,
        "poster": "https://image.tmdb.org/t/p/w500/uS9m8OBk1A8eM9I042bx8XXpqAq.jpg"
    },
    {
        "title": "Get Out",
        "genre": "Thriller",
        "rating": "7.8",
        "year": 2017,
        "poster": "https://image.tmdb.org/t/p/w500/tFXcEccSQMf3lfhfXKSU9iRBpa3.jpg"
    },
    {
        "title": "Superbad",
        "genre": "Comedy",
        "rating": "7.6",
        "year": 2007,
        "poster": "https://image.tmdb.org/t/p/w500/ek8e8txUyUwd2BNqj6lFEerJfbq.jpg"
    },
    {
        "title": "Home Alone",
        "genre": "Comedy",
        "rating": "7.7",
        "year": 1990,
        "poster": "https://image.tmdb.org/t/p/w500/onTSipZ8R3bliBdKfPtsDuHTdlL.jpg"
    },
    {
        "title": "The Devil Wears Prada",
        "genre": "Comedy",
        "rating": "6.9",
        "year": 2006,
        "poster": "https://image.tmdb.org/t/p/w500/8912AsVuS7Sj915apArUFbv6F9L.jpg"
    },
    {
        "title": "Mean Girls",
        "genre": "Comedy",
        "rating": "7.1",
        "year": 2004,
        "poster": "https://image.tmdb.org/t/p/w500/2ZkuQXvVhh45uSvkBej4S7Ix1NJ.jpg"
    },
    {
        "title": "Finding Nemo",
        "genre": "Animation",
        "rating": "8.2",
        "year": 2003,
        "poster": "https://image.tmdb.org/t/p/w500/eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg"
    },
    {
        "title": "Inside Out",
        "genre": "Animation",
        "rating": "8.1",
        "year": 2015,
        "poster": "https://image.tmdb.org/t/p/w500/2H1TmgdfNtsKlU9jKdeNyYL5y8T.jpg"
    },
    {
        "title": "Coco",
        "genre": "Animation",
        "rating": "8.4",
        "year": 2017,
        "poster": "https://image.tmdb.org/t/p/w500/gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg"
    },
    {
        "title": "Spider-Man: Into the Spider-Verse",
        "genre": "Animation",
        "rating": "8.4",
        "year": 2018,
        "poster": "https://image.tmdb.org/t/p/w500/iiZZdoQBEYBv6id8su7ImL0oCbD.jpg"
    },
    {
        "title": "The Lion King",
        "genre": "Animation",
        "rating": "8.5",
        "year": 1994,
        "poster": "https://image.tmdb.org/t/p/w500/sKCr78MXSLixwmZ8DyJLrpMsd15.jpg"
    },
    {
        "title": "Whiplash",
        "genre": "Drama",
        "rating": "8.5",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/7fn624j5lj3xTme2SgiLCeuedmO.jpg"
    },
    {
        "title": "The Shawshank Redemption",
        "genre": "Drama",
        "rating": "9.3",
        "year": 1994,
        "poster": "https://image.tmdb.org/t/p/w500/9cqNxx0GxF0bflZmeSMuL5tnGzr.jpg"
    },
    {
        "title": "Forrest Gump",
        "genre": "Drama",
        "rating": "8.8",
        "year": 1994,
        "poster": "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg"
    },
    {
        "title": "The Green Mile",
        "genre": "Drama",
        "rating": "8.6",
        "year": 1999,
        "poster": "https://image.tmdb.org/t/p/w500/8VG8fDNiy50H4FedGwdSVUPoaJe.jpg"
    },
    {
        "title": "Oppenheimer",
        "genre": "Drama",
        "rating": "8.3",
        "year": 2023,
        "poster": "https://image.tmdb.org/t/p/w500/ptpr0kGAckfQkJeJIt8st5dglvd.jpg"
    },
    {
        "title": "The Batman",
        "genre": "Action",
        "rating": "7.8",
        "year": 2022,
        "poster": "https://image.tmdb.org/t/p/w500/74xTEgt7R36Fpooo50r9T25onhq.jpg"
    },
    {
        "title": "The Grand Budapest Hotel",
        "genre": "Comedy",
        "rating": "8.1",
        "year": 2014,
        "poster": "https://image.tmdb.org/t/p/w500/eWdyYQreja6JGCzqHWXpWHDrrPo.jpg"
    },
    {
        "title": "Deadpool",
        "genre": "Action",
        "rating": "8.0",
        "year": 2016,
        "poster": "https://image.tmdb.org/t/p/w500/zq8Cl3PNIDGU3iWNRoc5nEZ6pCe.jpg"
    },
    {
        "title": "The Truman Show",
        "genre": "Drama",
        "rating": "8.2",
        "year": 1998,
        "poster": "https://image.tmdb.org/t/p/w500/vuza0WqY239yBXOadKlGwJsZJFE.jpg"
    },
    {
        "title": "Ratatouille",
        "genre": "Animation",
        "rating": "8.1",
        "year": 2007,
        "poster": "https://image.tmdb.org/t/p/w500/t3vaWRPSf6WjDSamIkKDs1iQWna.jpg"
    }
]


# Movie Descriptions

descriptions = {
    "Interstellar": "A team of explorers travels beyond this galaxy to find a new home for humanity.",
    "The Dark Knight": "Batman faces his greatest challenge when the Joker brings chaos to Gotham City.",
    "Titanic": "A young couple from different social backgrounds fall in love aboard the legendary Titanic.",
    "The Conjuring": "Paranormal investigators help a family experiencing terrifying supernatural events.",
    "Joker": "A troubled comedian struggles with society and begins a dark transformation.",
    "The Hangover": "Three friends wake up after a wild night in Las Vegas with no memory of what happened.",
    "Avengers: Endgame": "The Avengers reunite to reverse the destruction caused by Thanos.",
    "La La Land": "A musician and an aspiring actress fall in love while chasing their dreams in Los Angeles.",
    "It": "A group of children face a terrifying supernatural creature in their town.",
    "Inception": "A skilled thief enters people's dreams to steal and plant ideas.",
    "Knives Out": "A detective investigates the mysterious death of a wealthy crime novelist.",
    "The Super Mario Bros. Movie": "Mario and Luigi embark on an adventure in a magical kingdom."
}

for movie in movies:
    movie["description"] = descriptions.get(
        movie["title"], "Discover this movie on CineMatch."
    )



@app.route("/")
def home():

    trending_movies = sorted(
        movies,
        key=lambda movie: float(movie["rating"]),
        reverse=True
    )[:6]

    featured_movies = movies[6:12]

    return render_template(
        "index.html",
        movies=trending_movies,
        featured_movies=featured_movies
    )



@app.route("/explore")
def explore():
    search = request.args.get("search", "").lower()
    genre = request.args.get("genre", "")
    year = request.args.get("year", "")
    sort = request.args.get("sort", "")

    filtered_movies = movies.copy()

    if search:
        filtered_movies = [
            movie for movie in filtered_movies
            if search in movie["title"].lower()
        ]

    if genre:
        filtered_movies = [
            movie for movie in filtered_movies
            if movie["genre"] == genre
        ]

    if year:
        filtered_movies = [
            movie for movie in filtered_movies
            if str(movie["year"]) == year
        ]    

    if sort == "highest":
        filtered_movies.sort(key=lambda movie: float(movie["rating"]), reverse=True)

    elif sort == "lowest":
        filtered_movies.sort(key=lambda movie: float(movie["rating"]))

    elif sort == "newest":
        filtered_movies.sort(key=lambda movie: movie["year"], reverse=True)

    elif sort == "oldest":
        filtered_movies.sort(key=lambda movie: movie["year"])    

    return render_template(
        "explore.html",
        movies=filtered_movies
    )




@app.route("/movie/<title>")
def movie_details(title):
    selected_movie = None

    for movie in movies:
        if movie["title"].lower() == title.lower():
            selected_movie = movie
            break

    if selected_movie:
        connection = sqlite3.connect("cinematch.db")

        user_rating = None

        if "user_id" in session:
            result = connection.execute(
                "SELECT rating FROM ratings WHERE movie_title = ? AND user_id = ?",
                (selected_movie["title"], session["user_id"])
            ).fetchone()

            if result:
                user_rating = result[0]

        summary = connection.execute(
            "SELECT AVG(rating), COUNT(*) FROM ratings WHERE movie_title = ?",
            (selected_movie["title"],)
        ).fetchone()

        average_rating = None
        rating_count = summary[1]

        if rating_count > 0:
            average_rating = round(summary[0], 1)

        reviews = connection.execute(
            "SELECT id, reviewer_name, review, user_id FROM reviews WHERE movie_title = ?",
            (selected_movie["title"],)
        ).fetchall()

        connection.close()

        return render_template(
            "movie_details.html",
            movie=selected_movie,
            user_rating=user_rating,
            average_rating=average_rating,
            rating_count=rating_count,
            reviews=reviews
        )

    return "Movie not found", 404



@app.route("/rate_movie/<title>", methods=["POST"])
def rate_movie(title):

    user_rating = request.form.get("rating")

    if user_rating and user_rating.isdigit():

        user_rating = int(user_rating)

        if 1 <= user_rating <= 10:

            if "user_id" not in session:
                import uuid
                session["user_id"] = str(uuid.uuid4())

            connection = sqlite3.connect("cinematch.db")

            connection.execute("""
                INSERT INTO ratings (movie_title, user_id, rating)
                VALUES (?, ?, ?)
                ON CONFLICT(movie_title, user_id)
                DO UPDATE SET rating = excluded.rating
            """, (title, session["user_id"], user_rating))

            connection.commit()
            connection.close()

            flash("Your rating has been submitted! ★")

        else:
            flash("Please select a rating from 1 to 10.")

    else:
        flash("Please select a valid rating.")

    return redirect(url_for("movie_details", title=title))


@app.route("/add_review/<title>", methods=["POST"])
def add_review(title):

    review_text = request.form.get("review", "").strip()
    reviewer_name = request.form.get("reviewer_name", "").strip()

    if review_text and reviewer_name:

        if "user_id" not in session:
            import uuid
            session["user_id"] = str(uuid.uuid4())

        connection = sqlite3.connect("cinematch.db")

        connection.execute(
            "INSERT INTO reviews (movie_title, user_id, review, reviewer_name) VALUES (?, ?, ?, ?)",
            (title, session["user_id"], review_text, reviewer_name)
        )

        connection.commit()
        connection.close()

        flash("Your review has been submitted!")

    else:
        flash("Please enter your name and review.")

    return redirect(url_for("movie_details", title=title))


@app.route("/delete_review/<int:review_id>", methods=["POST"])
def delete_review(review_id):

    if "user_id" in session:

        connection = sqlite3.connect("cinematch.db")

        connection.execute(
            "DELETE FROM reviews WHERE id = ? AND user_id = ?",
            (review_id, session["user_id"])
        )

        connection.commit()
        connection.close()

        flash("Your review has been deleted!")

    return redirect(request.referrer or url_for("explore"))

@app.route("/edit_review/<int:review_id>", methods=["POST"])
def edit_review(review_id):

    updated_review = request.form.get("review", "").strip()

    if "user_id" in session and updated_review:

        connection = sqlite3.connect("cinematch.db")

        connection.execute(
            "UPDATE reviews SET review = ? WHERE id = ? AND user_id = ?",
            (updated_review, review_id, session["user_id"])
        )

        connection.commit()
        connection.close()

        flash("Your review has been updated!")

    return redirect(request.referrer or url_for("explore"))


@app.route("/watchlist")
def watchlist():
    saved_titles = session.get("watchlist", [])

    saved_movies = [
        movie for movie in movies
        if movie["title"] in saved_titles
    ]

    return render_template(
        "watchlist.html",
        movies=saved_movies
    )


@app.route("/add_to_watchlist/<title>", methods=["POST"])
def add_to_watchlist(title):
    if "watchlist" not in session:
        session["watchlist"] = []

    if title not in session["watchlist"]:
        session["watchlist"].append(title)

    session.modified = True
    flash("Movie added to your Watchlist! 🎬")

    return redirect(url_for("movie_details", title=title))


@app.route("/remove_from_watchlist/<title>", methods=["POST"])
def remove_from_watchlist(title):
    saved_titles = session.get("watchlist", [])

    if title in saved_titles:
        saved_titles.remove(title)

    session["watchlist"] = saved_titles

    return redirect(url_for("watchlist"))



@app.route("/recommendations", methods=["GET", "POST"])
def recommendations():

    recommended_movies = []
    selected_genre = ""
    recommendation_title = "Popular Picks for You"

    if request.method == "POST":
        selected_genre = request.form.get("genre", "")

    # If the user selects a genre, show that genre first
    if selected_genre:

        recommended_movies = [
            movie for movie in movies
            if selected_genre.lower() in movie["genre"].lower()
        ]

    else:

        genre_scores = {}
        genre_counts = {}

        if "user_id" in session:

            connection = sqlite3.connect("cinematch.db")

            user_ratings = connection.execute(
                "SELECT movie_title, rating FROM ratings WHERE user_id = ?",
                (session["user_id"],)
            ).fetchall()

            connection.close()

            for movie_title, rating in user_ratings:

                for movie in movies:

                    if movie["title"] == movie_title:

                        genre = movie["genre"]

                        if genre not in genre_scores:
                            genre_scores[genre] = 0
                            genre_counts[genre] = 0

                        genre_scores[genre] += rating
                        genre_counts[genre] += 1

        if genre_scores:
            recommendation_title = "Recommended for You"

            genre_averages = {}

            for genre in genre_scores:
                genre_averages[genre] = genre_scores[genre] / genre_counts[genre]

            best_genre = max(genre_averages, key=genre_averages.get)

            rated_titles = [title for title, rating in user_ratings]

            recommended_movies = [
                movie for movie in movies
                if movie["genre"] == best_genre
                and movie["title"] not in rated_titles
            ]

        else:

            recommended_movies = sorted(
                movies,
                key=lambda movie: float(movie["rating"]),
                reverse=True
            )[:6]

    return render_template(
        "recommendations.html",
        movies=recommended_movies,
        selected_genre=selected_genre,
        recommendation_title=recommendation_title
    )


@app.route("/favorites")
def favorites():
    favorite_titles = session.get("favorites", [])

    favorite_movies = [
        movie for movie in movies
        if movie["title"] in favorite_titles
    ]

    return render_template(
        "favorites.html",
        movies=favorite_movies
    )


@app.route("/add_favorite/<title>", methods=["POST"])
def add_favorite(title):
    if "favorites" not in session:
        session["favorites"] = []

    if title not in session["favorites"]:
        session["favorites"].append(title)

    session.modified = True
    flash("Movie added to your Favourites! ♡")

    return redirect(url_for("movie_details", title=title))


@app.route("/remove_favorite/<title>", methods=["POST"])
def remove_favorite(title):
    favorites = session.get("favorites", [])

    if title in favorites:
        favorites.remove(title)

    session["favorites"] = favorites
    session.modified = True

    return redirect(url_for("favorites"))


if __name__ == "__main__":
    app.run(debug=True)
