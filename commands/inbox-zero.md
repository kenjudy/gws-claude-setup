Process my inbox to zero using the Google Workspace CLI.

## Triage

1. Get full inbox: `gws gmail +triage`
2. For ambiguous senders, read the thread before categorizing: `gws gmail +read --id MESSAGE_ID`
3. Categorize each unread thread as:
   - **Reply needed**: draft a reply for approval before sending
   - **Action item**: create a task in Google Tasks (Stride list)
   - **FYI / read**: mark as read, keep in inbox
   - **Newsletter/promo**: archive (remove from inbox)

Present a triage summary grouped by category and get approval before taking bulk action.

## Taking action

**Mark as read** (FYI threads — keep in inbox):
```bash
gws gmail users threads modify \
  --params '{"userId":"me","id":"THREAD_ID"}' \
  --json '{"removeLabelIds":["UNREAD"]}'
```

**Archive** (newsletters/promos — remove from inbox AND mark read):
```bash
gws gmail users threads modify \
  --params '{"userId":"me","id":"THREAD_ID"}' \
  --json '{"removeLabelIds":["INBOX","UNREAD"]}'
```

Always remove both `INBOX` and `UNREAD` when archiving. Removing only `INBOX` leaves the thread
counted in Gmail's global unread badge even though it is no longer in the inbox.

If `threads modify` fails for a thread, fall back to `users messages modify` with the same ID:
```bash
gws gmail users messages modify \
  --params '{"userId":"me","id":"MESSAGE_ID"}' \
  --json '{"removeLabelIds":["INBOX","UNREAD"]}'
```

Process in bash loops for efficiency:
```bash
# Mark as read (FYI — keep in inbox)
for id in ID1 ID2 ID3; do
  gws gmail users threads modify \
    --params "{\"userId\":\"me\",\"id\":\"$id\"}" \
    --json '{"removeLabelIds":["UNREAD"]}' 2>&1 | grep -q '"id"' && echo "✓ $id" || echo "✗ $id"
done

# Archive (newsletter/promo — remove from inbox and mark read)
for id in ID1 ID2 ID3; do
  gws gmail users threads modify \
    --params "{\"userId\":\"me\",\"id\":\"$id\"}" \
    --json '{"removeLabelIds":["INBOX","UNREAD"]}' 2>&1 | grep -q '"id"' && echo "✓ $id" || echo "✗ $id"
done
```

**Draft replies** using the Gmail MCP tool (has draft-write scope):
`mcp__claude_ai_Gmail__create_draft` with `replyToMessageId` set to the last message in the thread.

**Create tasks** in the Stride Google Tasks list:
```bash
gws tasks tasks insert \
  --params '{"tasklist":"STRIDE_LIST_ID"}' \
  --json '{"title":"...","notes":"..."}'
```
Get the Stride list ID with: `gws tasks tasklists list --params '{"userId":"me"}'`

## Rules

- NEVER send an email without explicit approval — always show draft first
- FYI emails stay in inbox, just marked read — only newsletters/promos get archived
- The Gmail MCP connector (`mcp__claude_ai_Gmail__*`) has read + draft scopes only; use `gws` for all label modifications
- Create tasks for anything with a clear action item; push them to the Stride Google Tasks list
- If new emails arrive during processing, triage them in a follow-up pass

## End report

X replied (drafts), X tasks created, X marked read, X archived, X remaining unread (action items).
