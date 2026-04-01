Process my inbox to zero using the Google Workspace CLI.

1. Get full inbox triage: `gws gmail +triage`
2. For each unread email, categorize as:
   - **Reply needed**: draft a reply, show me for approval before sending
   - **Action item**: create a task with `gws tasks tasks insert`
   - **FYI / read**: archive it
   - **Newsletter/promo**: archive it
3. For emails needing replies, draft using context from the thread
4. Archive processed emails: `gws gmail users messages modify --json '{"removeLabelIds": ["INBOX"]}'`

Rules:
- NEVER send an email without my explicit approval — always show draft first
- Show me a summary of what you're about to archive before archiving in bulk
- Create tasks in Google Tasks for anything with a clear action item

End with a report: X replied, X tasks created, X archived, X remaining.
