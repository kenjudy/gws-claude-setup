Create a Google Slides presentation from the content I provide.

Given the content:

1. Analyze the structure and identify:
   - A clear title
   - 4-8 logical sections/slides
   - 2-4 bullet points per slide
   - Any data that should be visualized

2. Create the presentation:
   `gws slides presentations create --json '{"title": "TITLE"}'`

3. Get the blank presentation to find object IDs:
   `gws slides presentations get --params '{"presentationId": "PRES_ID"}'`

4. Populate each slide using batchUpdate with insertText requests

5. Return:
   - The Google Slides URL: `https://docs.google.com/presentation/d/PRES_ID`
   - A summary of the slide structure created

Keep slides concise — titles + bullets only. No walls of text. One key idea per slide.
