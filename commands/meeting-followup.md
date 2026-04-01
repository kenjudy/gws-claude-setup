Process meeting follow-up. I'll provide the meeting transcript or notes.

Given the meeting content:

1. Generate a concise meeting summary (3-5 sentences)
2. Extract all action items with owners and deadlines
3. Save summary to Google Docs:
   `gws docs documents create --json '{"title": "Meeting Summary - DATE"}'`
   Then populate with batchUpdate
4. Draft a follow-up email to attendees with summary and action items:
   `gws gmail +send` (ask me to review before sending)
5. Create tasks for any action items assigned to me:
   `gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{"title": "...", "due": "..."}'`

Format output as:
- **Summary**: paragraph summary
- **Action items**: table with owner, task, deadline
- **Follow-up email draft**: ready to review
- **Tasks created**: list of tasks added
