# Claude Agent for tier lists

Tiermaker has too many ads for me and often doesn't have the tier lists I am looking for with my friends. Sometimes we just want really niche tier lists that just don't appear. I figured claude should have this ability if I pay so much for it. When you type a topic, haiku will get items from Wikipedia and make a list, to which you can drag the photos into tiers.

The magic stuff is the .claude/agents files. The python and html files are needed to render the page and start a live server for you to visit in your browser. This is not intended to be a community website or anything of that nature, it is meant to be a fun script you run with friends over a discord server or hanging out on the couch. 

You dont even have to have your tier lists persist: In `CLAUDE.md`, set `SAVE_DATA=1` to keep generated data files across topics, or `0` to clear them each time.

## How you can run this with Claude Code 

Clone this repo into a new folder, this is a standalone project. Then spin up claude and ask for a tier list about anything.

The CLAUDE.md tells agent what this project is about and will start the live server for you when its done. 

There is a search function on the app, so if you come up with new ideas, you dont have to ask claude code directly just follow:

## Runing the tier list site on its own

```
pip install flask requests
python3 app.py
```

Open `http://localhost:5050`.

## How to make this project yours

**Custom items** — Drop a JSON file in `data/` named `{topic-slug}.json`. The app checks there before hitting Wikipedia.

```json
[
  {"name": "Item Name", "search": "Wikipedia search query"},
  {"name": "Another Item"}
]
```

**Port** — Change the port at the bottom of `app.py`. Default is `5050`.


## This project will actively change

Given the unpredictability of Claude Code, I will probably change this as I find edge cases I didn't discover in older versions. 

## Gen AI Warning

Claude Opus 4.6 was used in every step of the development of this project; including but not limited to: the python code, the html, the .claude/agents files. The work is the reflection of my own thoughts and effort. 