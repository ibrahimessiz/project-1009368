## 2026-12-26 - Claude
- Prompt: Help me set up the project step by step (Git, folder, GitHub).
- Used: setup commands, .gitignore content, README title, project plan.
## 2026-12-26 - Claude
- Prompt: Help me install Flask and make the first page.
- Used: venv commands, the small "hello" route example
- Prompt: Format my README and check it.
- Used: headings and list formatting, corrected the users line.
- Prompt: Help me write the users and elections tables.
- Used: the users table and the elections table structure.
## 2026-12-26 - Claude
- Prompt: Help me write and test the database tables.
- Used: the table templates for users, elections, candidates and ballots, and the test commands.
- My own changes: I filled in the column types and referenced tables, added the missing columns and foreign keys to ballots, put the tables into schema.sql, and ran the tests.


## 2026-12-27 - Claude
- Prompt: Help me build the register page and run it.
- Used: layout.html, most of the register form, the /register route, and help with the flask run error.
- My own changes: I wrote the confirmation field and put the code into my files.

- Prompt: Help me save registered users to the database and fix errors in my code.
- Used: the register route template, the database insert lines, indentation and validation fixes.
- My own changes: I wrote the password and confirmation lines and tested the page.

- Prompt: Help me handle duplicate usernames.
- Used: the try / except / finally block.
- My own changes: I wrote the confirmation input in register.html, the password and confirmation lines and the password match check in app.py, added the code to my files, fixed the problems that were pointed out, and tested the page.

- Prompt: Help me build login and logout.
- Used: the login and logout code and the fix for the duplicated route.
- My own changes: I wrote login.html by adapting register.html, filled in the password, user id and template lines, and tested login and logout.

- My own work: I completed the get_db, is_empty, and passwords_match functions, updated the app.py file, and tested the login/logout processes.
- Request: Help me create the helpers.py file.
- Codes used in the answer: login_required, function skeletons, and help in the app.py code.

- Prompt: Help me create and list elections, fix errors and add run instructions.
- Used: the database creation code, the two election routes, elections.html, the fixes and the README run section.
- My own changes: I added the code to my files and tested the pages.

## 2026-12-27 - Claude
- Prompt: Help me add edit and delete for elections.
- Used: the edit and delete routes, edit_election.html and elections.html.
- My own changes: I filled in the column and table names, added the code to my files and tested edit and delete.

- Prompt: Help me set up the project and build it step by step.
- Used: setup commands, explanations, and most of the code (routes, templates, database tables).
- My own changes: I created and edited the files, wrote some parts myself (the login.html form, column types, helper function lines) and tested the pages.


## 2026-12-28 - claude
- Prompt: Help with completing code while typing in app.py.
- Used: a few suggested lines; most suggestions were wrong and I did not keep them.
- My own changes: I tried writing parts of the code myself and corrected errors with Claude's help.

- Prompt: Help me build the voting page.
- Used: the vote function, vote.html and the Vote link.
- My own changes: I added them to my files and tested the page.

- Prompt: Help me save votes and fix errors.
- Used: Claude explained the steps and gave most of the vote code.
- My own changes: I wrote the missing parts of the queries (table names and election id), put the code into app.py and tested it. When I got errors, Claude helped me fix them.

- I asked for help with voting; used mostly its code; I filled in some query parts, added it to app.py and tested it.

- 2026-12-28, Claude: gave an example and step-by-step hints for selection sort; I wrote selection_sort in helpers.py and tested it.

- 2026-12-28, Claude and VS Code suggestions: Claude described the steps of count_votes; code suggestions in VS Code helped me write it; I fixed the indentation and tested it.

- 2026-12-28, Claude and VS Code suggestions: Claude described the steps of run_off; most of the loop came from code suggestions; I fixed the indentation and the return line and tested it.

- 2026-12-28, Claude: gave me the results route and hints for grouping ballots; I filled in the election id and wrote the grouping lines.

- 2026-12-28, Claude: gave me the results route including the grouping; I filled in the three missing values and tested it.

- 2026-12-28, Claude: gave me most of the results page code and results.html; I tried writing some parts of it myself, filled in the missing values, added it to my files and tested it.

- 2026-12-28, Claude: gave me most of the code in the files. While working, I also tried writing my own version of some parts by looking at Claude's code.
- 2026-12-28, Claude: gave me the stats route, the SQL query, stats.html and the menu link; I filled in the JOIN table and GROUP BY column and tested it.

- 2026-12-28, Claude: He gave me an example in JavaScript code for the sorting control in the vote.html file and helped me step by step; I added it and tested it.

## 29.12.2026 - claude
- Claude: Tell me the first styles.css rule and layout.They helped me with the link line in HTML, fixed my errors, and provided some code snippets; I added them and tested them.

- 2026-12-29, Claude and code suggestions: Claude explained what the menu and mobile layout needed, showed a pattern and checked my code; I wrote my own version with help from code suggestions, added it to styles.css and tested it.
- 2026-12-29, Claude: told me how to make the home page; I added index.html and changed the index route, and tested it.

- 2026-12-29, Claude: showed me how to use error.html and gave the lines for the error returns; I wrote error.html, changed the lines in app.py, adjusted two messages and tested it.

## 30,12,2026 - claude
- Claude: checked my README sections and told me what was wrong; the Files and Design decisions text was drafted with AI help and corrected with that feedback.

- 2026-12-30, Claude: gave me the steps to record and upload the demo video; I recorded and uploaded it myself.