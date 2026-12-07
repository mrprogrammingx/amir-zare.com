---
title: "AgenTack: Ask Claude for a Website, Get a Live Link"
published: false
description: An MCP server that lets Claude publish the websites it writes. How to connect it, what it hosts, and a demo made from one sentence.
tags: claude, mcp, ai, webdev
cover_image: https://amirzare.com/images/agentack-cover.jpg
canonical_url: https://amirzare.com/blog/agentack-ask-claude-for-a-website/
date: 2026-12-08
---

[AgenTack](https://agentack.app) is an MCP server that lets Claude publish the websites it writes. You ask for a site, and instead of a block of HTML you get a live link like [yerevan-running-club.agentack.site](https://yerevan-running-club.agentack.site) that anyone can open.

## The last step was always yours

Claude is good at writing a landing page, a portfolio or an event page. Getting that page online is still on you: copy the code, make a repo, pick a host, deploy, set a domain. For a one-page site that takes longer than writing it did.

AgenTack removes that step. Claude writes the files and puts them online in the same conversation, and can update them later at the same address.

## What AgenTack is

AgenTack is a remote MCP (Model Context Protocol) server at `https://mcp.agentack.app/mcp`. MCP is the open standard Claude uses to call outside tools, so once AgenTack is connected, Claude can call its tools whenever a request calls for a website.

It gives Claude eight tools:

- `create_website`: Publish a new static site and return its live URL
- `update_website`: Replace a site's files with a new version at the same address
- `rename_website`: Change a site's address; the old one redirects for 90 days
- `list_websites`: List every site on the account
- `get_website`: Show one site's details and files
- `delete_website`: Take a site down
- `check_site_name`: Check whether an address is free, and suggest one if not
- `account_status`: Show the plan's limits and usage

## Connect it in four steps

Setup takes about a minute and needs no API key or code.

1. In Claude, open Plugins from the sidebar.
2. Search for [AgenTack](https://claude.ai/directory/agentack) and open the connector by Amir Zare.
3. Click Connect.
4. Enter your email and click Email me a sign-in link. Open the link within 15 minutes and you're back in Claude, connected.

There is no password. The sign-in link works once, and AgenTack uses your email only to sign you in.

## Demo: a website for a Yerevan running club

The whole request was one sentence: create a modern website for a Yerevan Running Club, use local and modern pictures.

!tweet[I built AgenTack so Claude can publish websites for you.\
\
Connect it once, then ask for a site.\
It is open source and free.\
\
I asked for a Yerevan Running Club website. 30 seconds later it was live:\
yerevan-running-club.agentack.site\
\
Try it: claude.ai/directory/agentack](https://x.com/AmirZareDev/status/2130033263754318285 "Amir Zare (@AmirZareDev) · December 7, 2026")

Claude checked the free address, wrote the page and published it with `create_website`. The result is live at [yerevan-running-club.agentack.site](https://yerevan-running-club.agentack.site):

- A full-screen hero, "Run the Pink City.", over Mount Ararat and the Yerevan skyline
- A live countdown to the next group run, on Yerevan time
- A weekly schedule, five route cards (the Cascade, Republic Square, Victory Park and more), an FAQ and a join section
- Real photos of Yerevan from Wikimedia Commons, credited in the footer

When the club's details change, asking Claude for the edit calls `update_website`, and the new version goes live at the same link.

## How it works and what it hosts

AgenTack hosts static sites: HTML, CSS, JavaScript, images, fonts and video. Each site gets its own subdomain on agentack.site. There is no server code, database or build step, which keeps publishing to a single tool call.

Standard account limits:

- Sites: 10
- Files per site: 100
- File size: 1 MiB
- Upload per request: 5 MiB
- Updates: Unlimited

Free trial accounts have lower limits and no JavaScript, forms or video, and a trial's sites are removed when the trial ends. Pages can load images, styles and fonts from other HTTPS addresses, so a site can use web fonts and hosted photos.

## Who it's for

AgenTack fits anyone who needs a page online today rather than a web project:

- Small businesses and clubs that want a simple site without a developer
- Founders testing a landing page or waitlist for an idea
- Event organizers who need a page per meetup, workshop or launch
- Developers who want Claude to ship prototypes and demos they can share

## Try it

Connect AgenTack from [Claude's Plugins page](https://claude.ai/directory/agentack), then ask Claude for any website. More at [agentack.app](https://agentack.app).
