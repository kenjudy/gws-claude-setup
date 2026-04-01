Prepare me for my next meeting using the Google Workspace CLI.

1. Get upcoming calendar events: `gws calendar +agenda`
2. Identify the next meeting (soonest upcoming event with attendees)
3. Run built-in meeting prep: `gws workflow +meeting-prep`
4. For each attendee, search email history: `gws gmail users messages list --params '{"userId": "me", "q": "from:ATTENDEE_EMAIL", "maxResults": 5}'`
5. Search Drive for relevant docs: `gws drive files list --params '{"q": "name contains '\''MEETING_TOPIC'\''", "orderBy": "modifiedTime desc"}'`

Present a one-page prep brief:
- **Meeting**: title, time, attendees
- **Email context**: recent threads with each attendee, any unresolved items
- **Relevant docs**: links to related Drive files
- **Suggested agenda**: based on context found
