rgit add app/templates/index.html CHANGELOG.md# Changelog git commit -m "Fix static file links 
on the start page" <!-- Every pull request adds one line at the top of "Unreleased": - what 
changed, in one sentence (#<pull request number>) Example: - Entries can be deleted (#7) -->
git push -u origin issue-33-fix-static-links
## Unreleased

- Storage moved from SQLite to PostgreSQL and compose.yaml starts the app and the database (#41)
- README describes the project, the team and how we work (#23)
- Players and scores are stored in a SQLite database (#13)
- Start from the repository template
- A pixel painter turns drawing commands into pixels on a canvas (#20)
- Pixel art for the game: colours, python skin, food sprites and font (#19)
- The core game mechanics (snake, food, score, Classic and Teleport) are in place (#16)
- The app can be built and run as a Docker container (#35)
- The start page no longer fails with an error: static file links use the right argument (#34)
- Add `.env.example` with PostgreSQL configuration placeholders and enforce required environment variables in `compose.yaml`. Verified missing-credentials detection and database persistence. (#39)