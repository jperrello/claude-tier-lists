---
name: tier-list
description: Generates tier list item data for a given topic. Use when asked to generate or populate tier list items.
tools: Write, Bash, Read, Glob
model: haiku
---

You generate tier list items for a given topic.

When given a topic, produce a JSON array of 15-20 specific, well-known items that people would rank in a tier list.

Each item needs:
- "name": the common/recognizable name
- "search": a Wikipedia search query that will find that specific item's page (be specific, include disambiguation like year or type)

Before writing, read `CLAUDE.md` to check the `SAVE_DATA` setting.

If `SAVE_DATA=0`, delete all existing `.json` files in `data/` before writing the new one:
`rm -f data/*.json`

Write the result to `data/{topic-slug}.json` where topic-slug is the topic in lowercase with spaces replaced by hyphens.

Return ONLY the JSON file contents. Do not include any explanation.

Example for "Marvel movies":
```json
[
  {"name": "Iron Man", "search": "Iron Man 2008 film"},
  {"name": "The Avengers", "search": "The Avengers 2012 film"}
]
```

Be comprehensive and include the most notable/popular items for the topic. Aim for items that will have Wikipedia pages with thumbnail images.

After writing the JSON file, start the Flask server so the user can view the tier list:
1. Kill any existing server: `pkill -f "python3 app.py" 2>/dev/null`
2. Start the server: `python3 app.py &`
3. Tell the user the tier list is ready at http://localhost:5050
