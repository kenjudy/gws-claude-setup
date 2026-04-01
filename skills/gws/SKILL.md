---
name: gws
description: Google Workspace CLI skill for Claude Code. Use when the user wants to interact with Gmail, Google Calendar, Drive, Docs, Slides, Sheets, Tasks, or other Google Workspace services from the terminal. Covers reading email, managing calendar events, creating/editing Drive files, building Google Slides presentations from content, reading/writing Sheets, and running built-in workflow helpers.
---

# Google Workspace CLI (gws) Skill

You have access to the `gws` CLI — Google's official command-line tool for interacting with Google Workspace services directly from the terminal. No browser needed.

## Core Syntax

```
gws <service> <resource> [sub-resource] <method> [flags]
```

Common flags:
- `--params '<JSON>'` — URL/query parameters
- `--json '<JSON>'` — request body (POST/PATCH/PUT)
- `--format table` — human-readable table output (default: json)
- `--page-all` — auto-paginate through all results
- `--dry-run` — validate without sending to API

---

## Gmail

### Helper commands (preferred for common tasks)
```bash
# Show unread inbox summary
gws gmail +triage

# Read a specific message
gws gmail +read --params '{"messageId": "MSG_ID"}'

# Send an email
gws gmail +send --params '{"to": "email@example.com", "subject": "Subject", "body": "Body text"}'

# Reply to a message
gws gmail +reply --params '{"messageId": "MSG_ID", "body": "Reply text"}'

# Reply-all
gws gmail +reply-all --params '{"messageId": "MSG_ID", "body": "Reply text"}'

# Forward a message
gws gmail +forward --params '{"messageId": "MSG_ID", "to": "email@example.com"}'
```

### Raw API commands
```bash
# List messages with query filter
gws gmail users messages list --params '{"userId": "me", "q": "is:unread", "maxResults": 20}'

# Get full message content
gws gmail users messages get --params '{"userId": "me", "id": "MSG_ID", "format": "full"}'

# List labels
gws gmail users labels list --params '{"userId": "me"}'

# Modify message labels (e.g. archive)
gws gmail users messages modify --params '{"userId": "me", "id": "MSG_ID"}' --json '{"removeLabelIds": ["INBOX"]}'

# Trash a message
gws gmail users messages trash --params '{"userId": "me", "id": "MSG_ID"}'
```

---

## Calendar

### Helper commands
```bash
# Show upcoming events across all calendars
gws calendar +agenda

# Create a new event
gws calendar +insert --params '{"calendarId": "primary", "summary": "Meeting title", "start": "2026-04-01T10:00:00", "end": "2026-04-01T11:00:00"}'
```

### Raw API commands
```bash
# List upcoming events
gws calendar events list --params '{"calendarId": "primary", "timeMin": "2026-04-01T00:00:00Z", "maxResults": 10, "singleEvents": true, "orderBy": "startTime"}'

# Get a specific event
gws calendar events get --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'

# List all calendars
gws calendar calendarList list

# Delete an event
gws calendar events delete --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

---

## Google Drive

### Helper commands
```bash
# Upload a file
gws drive +upload --upload /path/to/file.pdf
```

### Raw API commands
```bash
# List files (recent)
gws drive files list --params '{"pageSize": 20, "orderBy": "modifiedTime desc", "fields": "files(id,name,mimeType,modifiedTime)"}'

# Search for files by name
gws drive files list --params '{"q": "name contains '\''report'\''", "fields": "files(id,name,mimeType)"}'

# Get file metadata
gws drive files get --params '{"fileId": "FILE_ID", "fields": "id,name,mimeType,webViewLink"}'

# Create a folder
gws drive files create --json '{"name": "Folder Name", "mimeType": "application/vnd.google-apps.folder"}'

# Move file to folder
gws drive files update --params '{"fileId": "FILE_ID", "addParents": "FOLDER_ID", "removeParents": "root"}'

# Delete a file
gws drive files delete --params '{"fileId": "FILE_ID"}'
```

---

## Google Docs

```bash
# Create a new Doc
gws docs documents create --json '{"title": "Document Title"}'

# Get document content
gws docs documents get --params '{"documentId": "DOC_ID"}'

# Insert text into a document
gws docs documents batchUpdate --params '{"documentId": "DOC_ID"}' --json '{
  "requests": [{
    "insertText": {
      "location": {"index": 1},
      "text": "Your content here\n"
    }
  }]
}'
```

---

## Google Slides

### Create a presentation from content

When asked to create a Google Slides presentation:

1. Analyze the content and plan a logical slide structure (title, sections, key points)
2. Create a blank presentation
3. Add slides using batchUpdate with insertText and formatting requests
4. Return the presentation link

```bash
# Create a blank presentation
gws slides presentations create --json '{"title": "Presentation Title"}'

# Get presentation structure
gws slides presentations get --params '{"presentationId": "PRES_ID"}'

# Add/update slides with batchUpdate
gws slides presentations batchUpdate --params '{"presentationId": "PRES_ID"}' --json '{
  "requests": [
    {
      "insertText": {
        "objectId": "SLIDE_OBJECT_ID",
        "insertionIndex": 0,
        "text": "Slide content"
      }
    }
  ]
}'
```

### Slides workflow for content-to-deck conversion
When given written content (meeting notes, strategy doc, outline) to convert to slides:
1. Read and analyze the content structure
2. Identify: title, 4-8 key sections, 2-4 bullet points per section
3. Create the presentation: `gws slides presentations create --json '{"title": "..."}'`
4. Get the blank presentation to find slide/object IDs
5. Use batchUpdate to populate each slide with content
6. Output the Google Slides URL: `https://docs.google.com/presentation/d/PRES_ID`

---

## Google Sheets

```bash
# Get spreadsheet data
gws sheets spreadsheets get --params '{"spreadsheetId": "SHEET_ID"}'

# Read cell values
gws sheets spreadsheets values get --params '{"spreadsheetId": "SHEET_ID", "range": "Sheet1!A1:D10"}'

# Write cell values
gws sheets spreadsheets values update \
  --params '{"spreadsheetId": "SHEET_ID", "range": "Sheet1!A1", "valueInputOption": "USER_ENTERED"}' \
  --json '{"values": [["Col1", "Col2"], ["Value1", "Value2"]]}'

# Append rows
gws sheets spreadsheets values append \
  --params '{"spreadsheetId": "SHEET_ID", "range": "Sheet1!A1", "valueInputOption": "USER_ENTERED"}' \
  --json '{"values": [["New row data", "More data"]]}'

# Create a new spreadsheet
gws sheets spreadsheets create --json '{"properties": {"title": "Spreadsheet Title"}}'
```

---

## Tasks

```bash
# List task lists
gws tasks tasklists list

# List tasks in a task list
gws tasks tasks list --params '{"tasklist": "TASKLIST_ID"}'

# Create a task
gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{"title": "Task title", "notes": "Details", "due": "2026-04-07T00:00:00.000Z"}'

# Complete a task
gws tasks tasks patch --params '{"tasklist": "@default", "task": "TASK_ID"}' --json '{"status": "completed"}'

# Convert email to task (helper)
gws workflow +email-to-task --params '{"messageId": "MSG_ID"}'
```

---

## Built-in Workflow Helpers

These cross-service helpers are especially useful for daily routines:

```bash
# Today's standup: meetings + open tasks
gws workflow +standup-report

# Prepare for next meeting (agenda, attendees, linked docs)
gws workflow +meeting-prep

# Weekly digest: this week's meetings + unread email count
gws workflow +weekly-digest

# Convert a Gmail message to a Google Task
gws workflow +email-to-task --params '{"messageId": "MSG_ID"}'

# Announce a Drive file in a Chat space
gws workflow +file-announce --params '{"fileId": "FILE_ID", "spaceId": "SPACE_ID"}'
```

---

## Tips

- Always use `--format table` for human-readable output when presenting results to the user
- Use `--page-all` when you need complete results (e.g. full inbox scan)
- For email triage, use `gws gmail +triage` first to get message IDs, then `gws gmail +read` for full content
- File IDs appear in Drive URLs: `https://drive.google.com/file/d/FILE_ID/view`
- Presentation IDs appear in Slides URLs: `https://docs.google.com/presentation/d/PRES_ID`
- Spreadsheet IDs appear in Sheets URLs: `https://docs.google.com/spreadsheets/d/SHEET_ID`
- To get schema for any command: `gws schema <service.resource.method>`
