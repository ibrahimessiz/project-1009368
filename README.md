# Online Election System
Ibrahim Essiz - 1009368

## Description
This app is for online ranked elections where voters rank candidates and a winner is found across rounds. Users can register, log in, create or view elections, rank candidates, and inspect round-by-round results.

## Database design
- users: keeps user account info: username and password hash.
- elections: keeps election details such as title, status, and creator info.
- candidates: keeps each candidate's name and which election they belong to.
- ballots: keeps each voter's ranked choices for an election.

## Routes
- /register: creates a new user account.
- /login: signs an existing user into the system.
- /logout: ends the current user session.
- /elections: lists available elections.
- /elections/new: shows a form to create a new election and saves it.
- /vote: lets a voter rank candidates in an election.
- /results: shows the election rounds, eliminated candidates, and the winner.

## Page sketches
- Home page: shows a welcome overview, navigation links, and available elections.
- Vote page: shows a candidate list, dropdown boxes to rank candidates, and a submit button.
- Results page: shows votes in each round, eliminated candidates, and the final winner.

![Page sketches](sketch.png)

## How to run
pip install -r requirements.txt
flask run
