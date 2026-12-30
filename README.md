# Online Election System
Ibrahim Essiz - 1009368

## Description
This app is for online ranked elections where voters rank candidates and a winner is found across rounds. Users can register, log in, create elections, add candidates, vote, and see round-by-round results.

## Database design
- users: keeps the username and password hash.
- elections: keeps the title, status and creator of each election.
- candidates: keeps each candidate's name and election.
- ballots: keeps each voter's ranked choices for an election.

## Routes
- /: shows the home page.
- /register: creates a new user account.
- /login: signs a user in.
- /logout: ends the user session.
- /elections: lists the elections.
- /elections/new: creates a new election.
- /elections/<id>/edit: lets the owner rename an election.
- /elections/<id>/delete: lets the owner delete an election.
- /elections/<id>/candidates: lets the owner add candidates.
- /elections/<id>/vote: lets a user rank the candidates once.
- /elections/<id>/results: shows the votes in each round and the winner.
- /stats: shows the number of voters in each election.

## Page sketches
- Home page: shows a welcome text and navigation links.
- Vote page: shows the candidates, rank boxes and a submit button.
- Results page: shows the votes in each round and the winner.

![Page sketches](sketch.png)

## How to run
```
pip install -r requirements.txt
flask run
```

## Files
- app.py: handles all routes.
- helpers.py: login check, vote counting, runoff and selection sort.
- schema.sql: defines the four database tables.
- requirements.txt: lists the Python packages.
- AI_Log.md: records how AI tools were used.
- static/styles.css: colors and mobile layout.
- templates/: HTML pages.

## Design decisions
- Routes are in app.py and helper functions are in helpers.py to keep the code organized.
- Users, elections, candidates and ballots are stored in separate tables.
- A candidate needs more than half of the votes to win. Otherwise the candidate with the fewest votes is eliminated and the votes are counted again.
- selection_sort orders candidates from most to fewest votes in each round on the results page.

## Demo video
https://youtu.be/32LmKjOXzeg