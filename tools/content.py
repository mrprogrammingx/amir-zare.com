"""Site content for generated pages (projects, About, Community).

Edit facts here, then run `python3 tools/build.py`. Text may contain simple HTML.
"""

# Public profile and contact links: the one list used by the footer, the header Connect menu, /connect/, JSON-LD sameAs
# and the contact facts in kb.json. Only links that are public on the site; never the phone number or a personal email.
LINKS = {
    "email": "info@amirzare.com",  # the only public email address (also the only one allowed in kb.json)
    "linkedin": "https://linkedin.com/in/binahayat00",
    "telegram": "https://t.me/MrProgrammingX",
    "github": "https://github.com/mrprogrammingx",
    "huggingface": "https://huggingface.co/amirzaredev",
    "kaggle": "https://www.kaggle.com/amirzaredev",
    "youtube": "https://www.youtube.com/@AmirZareDev",
    "telegram_channel": "https://t.me/amirzarecom",
}

SITE = {
    "booking_url": "https://cal.com/amirzaredev",  # Cal.com: nav button, home "Work with me", /connect/, resume, llms.txt
    # "Ask about Amir" assistant (Hugging Face Space): section embed for the home #ask section, and the full Space page
    "assistant_section": "https://amirzaredev-ask-about-amir.static.hf.space/index.html?embed=section",
    "assistant_page": "https://huggingface.co/spaces/amirzaredev/ask-about-amir",
    "url": "https://amirzare.com",
    "old_url": "https://amir-zare.com",  # redirects (301) to url, keeping the path; still printed in the /connect/ QR code
    "name": "Amir Zare",
    "headline": "AI & Data Engineer",
    "description": "Amir Zare is an AI & Data Engineer and the founder of DataLayer, based in Yerevan, Armenia. "
                   "He builds data pipelines, analytics platforms, and production LLM applications.",
    "email": LINKS["email"],
    "location": "Yerevan, Armenia",
    "same_as": [LINKS[k] for k in ("linkedin", "telegram", "github", "huggingface", "kaggle", "youtube", "telegram_channel")],
    "portrait": "/images/amir-portrait.webp",
}

GH = "https://github.com/mrprogrammingx/"

AGENTACK_URL = "https://agentack.app/"  # the plain address: JSON-LD and anywhere a link isn't clicked


def agentack_link(campaign):
    """AgenTack link for an href; campaign: top_bar, intro, projects or home_card."""
    return f"{AGENTACK_URL}?utm_source=amirzare&amp;utm_medium=referral&amp;utm_campaign={campaign}"


# Former hand-written case studies, now generated at their original URLs with extra sections.
CASE_STUDIES = [
    {
        "slug": "run-walk", "path": "/run-walk/",
        "title": "Run/Walk Data Pipeline",
        "subtitle": "Batch telemetry pipeline: CSV &rarr; Parquet &rarr; DuckDB",
        "year": "2026", "category": "Data engineering", "status": "Open source",
        "image": "/images/run-walk.png", "image_fit": "cover",
        "summary": "An end-to-end batch pipeline that turns raw activity CSV files into fast, analytics-ready DuckDB tables, orchestrated by Apache Airflow and served through a Streamlit dashboard and a JSON API.",
        "highlights": ["Sub-second analytical queries", "Airflow-orchestrated", "Parquet data lake"],
        "problem": "CSV telemetry ingestion was slow and hard to query, blocking analytics.",
        "arch": {"flow": ["CSV sources", "Airflow: ingest &amp; validate", "Parquet data lake", "DuckDB warehouse"],
                 "out": ["Streamlit dashboard", "Flask JSON API"]},
        "features": [
            ("Incremental ingestion", "Batch ingestion with idempotent transforms, so re-runs are safe."),
            ("Validation", "Row-level validation and schema checks catch bad data early."),
            ("Columnar storage", "Raw CSV converted to compressed Parquet for smaller, faster reads."),
            ("Materialized tables", "DuckDB summary tables answer analytical queries in under a second."),
            ("Dashboards &amp; API", "A Streamlit dashboard and lightweight JSON endpoints for ad-hoc reporting."),
            ("Tested", "Pytest and CI-oriented sample dataset generation."),
        ],
        "built": [
            "Airflow DAGs that orchestrate dataset download, ingestion, and transformation stages.",
            "Ingestion that converts raw CSV activity datasets into optimized Parquet files inside a local data lake.",
            "SQL transformations that materialize summary tables in DuckDB: <code>daily_user_summary</code>, <code>daily_activity_counts</code>, and <code>daily_wrist_counts</code>.",
            "Interactive Streamlit dashboards for activity trends and user behavior, plus REST-style JSON endpoints in Flask.",
            "A Docker Compose development environment that includes the Airflow services.",
        ],
        "impact": [
            "Daily materialized reports that analysts can query in seconds instead of waiting for slow CSV loads.",
            "Smaller storage and less I/O by moving from raw CSV to compressed Parquet.",
            "Manual reporting replaced by automated dashboards and APIs.",
        ],
        "run": [
            ("Clone the repository", "git clone https://github.com/mrprogrammingx/run-walk-pipeline.git"),
            ("Install the Python dependencies and start Airflow, locally or with Docker Compose", None),
            ("Set the storage path for the Parquet outputs and trigger the DAG", None),
        ],
        "tech": ["Python", "Apache Airflow", "DuckDB", "Parquet", "SQL", "Streamlit", "Flask", "Docker Compose", "Pytest"],
        "links": [("Repository", GH + "run-walk-pipeline")],
    },
    {
        "slug": "analytics", "path": "/analytics/",
        "title": "Claude Code Analytics Platform",
        "subtitle": "Analytics and forecasting for AI coding telemetry",
        "year": "2026", "category": "Data engineering", "status": "Open source",
        "image": "/images/analytics.webp", "image_fit": "cover",
        "summary": "A complete analytics platform for AI telemetry monitoring: JSONL telemetry is normalized into a DuckDB warehouse and served through Streamlit dashboards, FastAPI analytics endpoints, and machine-learning forecasts.",
        "highlights": ["Analytics APIs", "Usage forecasting", "One-command run", "CI-tested"],
        "problem": "Telemetry was scattered and there was no central analytics API, so reporting was manual and slow.",
        "arch": {"flow": ["JSONL telemetry", "Ingest &amp; normalize", "DuckDB warehouse", "Pre-aggregations"],
                 "out": ["Streamlit dashboards", "FastAPI analytics API", "Forecasting model"]},
        "features": [
            ("Unified ingestion", "JSONL telemetry logs and employee datasets loaded into warehouse structures."),
            ("Validation", "Parsing, normalization, and data validation for large volumes of events."),
            ("Fast queries", "DuckDB storage tuned for local OLAP workloads, with pre-aggregations."),
            ("Analytics API", "FastAPI endpoints for events, metrics, user insights, and forecasts."),
            ("Forecasting", "Scikit-learn RandomForest models and forecasting pipelines."),
            ("Quality gates", "Pytest, Ruff, Black, isort, pre-commit hooks, and GitHub Actions CI."),
        ],
        "built": [
            "Ingestion pipelines that process JSONL telemetry logs and employee datasets into analytical warehouse structures.",
            "Streamlit dashboards for token usage, model utilization, peak activity periods, and user behavior.",
            "FastAPI services for events, metrics, user insights, and forecasting endpoints.",
            "Real-time simulation tooling that generates producer&ndash;consumer telemetry for event-streaming demos.",
            "Orchestration scripts that deploy and run the complete pipeline with one command.",
        ],
        "impact": [
            "Telemetry centralized behind programmatic APIs, replacing manual reporting.",
            "Reproducible dashboards and faster ad-hoc analysis for downstream services.",
        ],
        "run": [
            ("Clone the repository", "git clone https://github.com/mrprogrammingx/claude-code-analytics-platform.git"),
            ("Install the dependencies and run the ingestion and materialization scripts", None),
            ("Start the Streamlit dashboard and the FastAPI service to explore the data", None),
        ],
        "tech": ["Python", "DuckDB", "FastAPI", "Streamlit", "scikit-learn", "pandas", "Pytest", "Ruff", "GitHub Actions"],
        "links": [("Repository", GH + "claude-code-analytics-platform")],
    },
    {
        "slug": "classic-web-based-online-chat-application", "path": "/classic-web-based-online-chat-application/",
        "title": "Real-Time Chat Application",
        "subtitle": "Rooms, presence, and moderation over WebSockets",
        "year": "2026", "category": "Backend", "status": "Open source",
        "image": "/images/chat.webp", "image_fit": "cover",
        "summary": "A production-minded web chat built with FastAPI and SQLite (WAL): real-time messaging over WebSockets, presence, multi-device sessions, file sharing, and moderation, packaged with Docker and end-to-end tests.",
        "highlights": ["WebSockets", "Multi-device sessions", "pytest + Playwright"],
        "problem": "Teams need a small, reliable chat service with secure sessions and moderation that is easy to deploy and test.",
        "arch": {"flow": ["Browsers", "FastAPI (HTTP + WebSocket)", "SQLite (WAL)"],
                 "out": ["Admin dashboard", "File storage"]},
        "features": [
            ("Real-time messaging", "WebSocket updates for rooms and private messages."),
            ("Presence", "Multi-device sessions, multi-tab presence, AFK detection, and unread indicators."),
            ("Moderation", "Roles, bans, and room administration."),
            ("Secure sessions", "JWT-based authentication and session management."),
            ("File sharing", "File and image uploads with access-control rules."),
            ("Tested", "pytest and Playwright end-to-end tests, Docker-ready."),
        ],
        "built": [
            "A FastAPI server with async endpoints and WebSockets for real-time updates.",
            "Authentication, multi-room chat, private messaging, and session management.",
            "Moderation with bans, roles, and room administration.",
            "AFK detection, multi-tab presence logic, unread indicators, and persistent chat history.",
            "A Docker Compose setup for a reproducible local environment.",
        ],
        "impact": [
            "A small, deployable chat service for demos, internal tooling, or as a base for production features.",
            "Container-ready and able to scale behind a WebSocket-aware proxy.",
        ],
        "gallery": [
            ("/images/chat-rooms.webp", "Chat rooms list"),
            ("/images/chat-manage-room.webp", "Managing a chat room"),
            ("/images/chat-admin.webp", "Admin panel"),
        ],
        "run": [
            ("Clone the repository", "git clone https://github.com/mrprogrammingx/classic-web-based-online-chat-application.git"),
            ("Install the dependencies and set the environment variables", None),
            ("Start the server with uvicorn and open the app in a browser", None),
        ],
        "tech": ["Python", "FastAPI", "WebSockets", "SQLite (WAL)", "aiosqlite", "JWT", "JavaScript", "Docker", "pytest", "Playwright"],
        "links": [("Repository", GH + "classic-web-based-online-chat-application")],
    },
]

PROJECTS = [
    {
        "slug": "datalayer-evolution-agent",
        "title": "DataLayer Evolution Agent",
        "subtitle": "LLM growth intelligence, live in production",
        "year": "2026", "category": "AI / Agents", "status": "Live in production",
        "image": "/images/evolution-agent.webp", "image_fit": "cover",
        "summary": "A production system that turns DataLayer's product, marketing, and lead data into one prioritized "
                   "growth brief, emailed to the team every morning.",
        "highlights": ["Live in production", "4 data sources", "10 bugs caught pre-launch", "Built in 3 phases"],
        "problem": "Growth decisions at DataLayer relied on manually checking product, marketing, and lead data across scattered sources.",
        "built": [
            "A daily batch job that pulls data from the internal database, GA4, Search Console, and Reddit, then synthesizes it with an LLM into one prioritized &ldquo;Growth Brief&rdquo;.",
            "A deliberately minimal, production-safe stack (Flask, PostgreSQL, APScheduler, Docker). Heavier frameworks such as LangChain, vector databases, Celery, and Kubernetes were left out to keep the system auditable and easy to reason about.",
            "Least-privilege data access with separately scoped read-only and write database roles, so a bug in the write path can never compromise the read-only analysis.",
            "Graceful degradation across sources: a failed source is logged and surfaced instead of crashing the pipeline.",
            "LLM reliability by moving judgment into code: metrics are precomputed and passed as exact figures, outputs are re-sorted deterministically, and an anti-overclaiming design stops the model from claiming false causation on low-traffic data.",
            "An extension that finds leads and drafts customized outreach emails for each prospect, with every message reviewed before it is sent.",
        ],
        "impact": [
            "Running daily in production against real company data.",
            "Found and fixed a real data-integrity bug where internal test accounts were counted as paying customers.",
            "Delivered in three phases over one month, followed by a structured 8-angle code review that surfaced and fixed 10 bugs before production.",
        ],
        "tech": ["Python", "Flask", "PostgreSQL", "APScheduler", "Docker", "OpenAI SDK via OpenRouter", "GA4 / Search Console APIs", "PRAW", "Resend"],
        "links": [("Live product", "https://usedatalayer.com/products/evolution-agent"), ("Repository", GH + "datalayer-growth-agent")],
    },
    {
        "slug": "agentpages",  # AgenTack's old name: kept, the URL is linked and indexed and GitHub Pages can't redirect it
        "title": "AgenTack",
        "subtitle": "AI website maker for small businesses",
        "year": "2026", "category": "AI / Agents", "status": "Live",
        "image": "/images/agentpages.webp", "image_fit": "top",
        "summary": "An AI website maker for small businesses. You describe your business, and it makes and hosts the website. Customers can connect their own domain on paid plans.",
        "highlights": ["Describe your business", "Hosting included", "Own domain on paid plans"],
        "problem": "AI agents can write a web page in seconds, but putting it online still takes accounts, build steps, and settings.",
        "built": [
            "A web app at <a href=\"https://agentack.app/\" target=\"_blank\" rel=\"noopener\">agentack.app</a> where people describe a site in a chat or upload their files, then update or delete their sites in a dashboard.",
            "An HTTP API: an agent or script sends the site&rsquo;s files as JSON with its API key and gets back a live URL.",
            "An MCP server at <code>https://mcp.agentack.app/mcp</code> that gives AI apps tools to publish, update, rename, list, and delete sites.",
            "A separate service that shows the published sites. It can only read their files and never sees the database.",
            "Untrusted pages served with a sandbox Content Security Policy, each site at its own address, so a page can&rsquo;t read cookies or browser storage or act as AgenTack or another site.",
            "API keys stored only as hashes, sign-in links by email instead of passwords, and upload size limits.",
        ],
        "impact": ["Live at agentack.app and in active development."],
        "tech": ["Python", "FastAPI", "PostgreSQL", "Docker", "Cloudflare"],
        "links": [("Visit AgenTack", agentack_link("projects")), ("API docs", "https://agentack.app/agents/docs"), ("Sample site", "https://heyangaj.agentack.site/")],
        "writeup": "/blog/agentack-ask-claude-for-a-website/",
        "claude_listing": "https://claude.ai/directory/agentack",  # optional: the "Published on Claude" button (build.py claude_button)
        "visit": agentack_link("projects"),  # localized home cards: a link to the product next to the page link
        "site": AGENTACK_URL,  # JSON-LD
        # kb.json ("Ask about Amir"): facts added to the resume's; kb_tech replaces the resume's tech list
        "kb": ["AgenTack is an AI website maker for small businesses.",
               "Amir Zare is the founder of AgenTack.",
               "AgenTack customers describe their business, and AgenTack makes and hosts the website.",
               "AgenTack customers can connect their own domain on paid plans.",
               "AgenTack is free to try."],
        "kb_tech": ["Python", "FastAPI", "PostgreSQL", "Docker", "Cloudflare"],
        "note": "The source code is in a private repository.",
    },
    {
        "slug": "flowfleet",
        "title": "FlowFleet",
        "subtitle": "Real-time logistics data platform",
        "year": "2026", "category": "Data engineering", "status": "Built in 8 phases",
        "image": "/images/flowfleet.webp", "image_fit": "contain",
        "summary": "A production-style real-time streaming platform for a fictional delivery company: change data capture "
                   "from PostgreSQL into Kafka and Flink, deployed on Kubernetes and load-tested to 50,000 events per second.",
        "highlights": ["Load-tested to 50k events/sec", "p50/p95/p99 latency tracked", "8 phases with tests and notes"],
        "problem": "A delivery company needs live driver locations, geofencing, and analytics from operational data, without losing or duplicating events when things fail.",
        "built": [
            "Change data capture from PostgreSQL/PostGIS with Debezium, covering snapshot versus streaming modes, tombstones, and replication slot and connector recovery.",
            "Kafka topics with Avro and Schema Registry, a high-volume driver-location simulator, and consumer-group rebalancing tests.",
            "Apache Flink jobs in Java 21 using keyed state, event-time windows, watermarks, timers, and side outputs, including broadcast-state geofencing with JTS.",
            "Sinks to TimescaleDB and ClickHouse with batching, retries, and idempotent writes, plus BigQuery for analytics.",
            "Failure handling: a dead-letter queue for poison messages, late-data handling, checkpoint and savepoint recovery, and backpressure experiments.",
            "Deployment on Kubernetes with Helm, the Flink Kubernetes Operator (savepoint-based upgrades), and Argo CD (app-of-apps GitOps).",
        ],
        "impact": [
            "Load-tested from 1k to 50k events per second with a live-adjustable rate generator and end-to-end p50/p95/p99 latency histograms.",
            "Tuned throughput and added the Flink autoscaler and a consumer HPA.",
            "Prometheus and Grafana observability across the whole pipeline.",
        ],
        "tech": ["Java 21", "Spring Boot", "PostgreSQL/PostGIS", "Debezium", "Apache Kafka", "Avro", "Schema Registry", "Apache Flink", "TimescaleDB", "ClickHouse", "BigQuery", "Kubernetes", "Helm", "Argo CD", "Prometheus", "Grafana"],
        "links": [("Repository", GH + "real-time-logistics-data-platform")],
    },
    {
        "slug": "cookie-cats-ab-test",
        "embed": {"src": "https://amirzaredev-ab-test-analyzer.static.hf.space/index.html", "height": 1100, "title": "A/B Test Analyzer"},
        "title": "A/B Test Analysis: Cookie Cats",
        "subtitle": "Does moving a game's progress gate hurt retention?",
        "year": "2026", "category": "Analytics", "status": "Published",
        "image": "/images/ab-test.webp", "image_fit": "contain-light",
        "summary": "A rigorous analysis of a 90,189-player mobile-game experiment that tested moving the first progress gate from level 30 to level 40.",
        "highlights": ["90,189 players", "&minus;0.82 pp 7-day retention", "Holm-adjusted p = 0.0047"],
        "problem": "Does moving a mobile game&rsquo;s first progress gate from level 30 to 40 help or hurt retention? Gut feeling isn&rsquo;t an answer; the data had to decide.",
        "built": [
            "Experiment-validity checks: sample ratio mismatch (chi-square), duplicate and missing-data checks, and outlier handling with medians and rank tests.",
            "A minimum-detectable-effect power analysis and Holm&ndash;Bonferroni correction for multiple tests.",
            "Post-treatment segmentation, clearly labelled as descriptive only.",
            "An interactive Tableau Public dashboard of the results.",
        ],
        "impact": [
            "Found a statistically significant 0.82 percentage-point (4.3% relative) drop in 7-day retention (95% CI &minus;1.33 to &minus;0.31 pp; Holm-adjusted p = 0.0047).",
            "Recommended keeping the gate at level 30.",
        ],
        "tech": ["Python", "pandas", "SciPy", "statsmodels", "Matplotlib", "Tableau"],
        "links": [("Kaggle notebook", "https://www.kaggle.com/code/amirzaredev/cookie-cats-a-b-test-gate-30-vs-40"), ("Live A/B Test Analyzer (Hugging Face)", "https://huggingface.co/spaces/amirzaredev/ab-test-analyzer"), ("Tableau dashboard", "https://public.tableau.com/app/profile/amir.zare8388/viz/CookieCatsABTestGatePlacement/Dashboard1"), ("Repository", GH + "cookie-cats-ab-test")],
    },
    {
        "slug": "crypto-analytics-lakehouse",
        "title": "Crypto Analytics Lakehouse",
        "subtitle": "From real-time trades to analytics-ready models",
        "year": "2026", "category": "Data engineering", "status": "Extending",
        "image": "/images/crypto-lakehouse.webp", "image_fit": "contain",
        "summary": "An end-to-end crypto analytics lakehouse: hourly Spark ingestion, Kafka streaming, and dbt models organized as a tested medallion pipeline.",
        "highlights": ["Hourly ingestion", "dbt tests in CI", "Terraform on GCP"],
        "problem": "Crypto market data arrives constantly and raw; analysts need trustworthy, modeled, analytics-ready datasets.",
        "built": [
            "Ingestion pipelines for cryptocurrency market data with Apache Kafka and batch workflows, with hourly Spark ingestion running on GitHub Actions.",
            "A lakehouse on Parquet and DuckDB for efficient storage and analytical querying.",
            "dbt models as a 4-layer medallion pipeline (staging, bronze, silver, gold) with not_null and unique tests running in CI against DuckDB and BigQuery.",
            "ETL/ELT orchestration with Apache Airflow, and GCP infrastructure provisioned with Terraform.",
            "Dimensional, analytics-ready models and dashboards for market trends.",
        ],
        "impact": [
            "Automated, tested, and documented pipelines, with dbt documentation published on GitHub Pages.",
            "Now extending the platform with Snowflake, AI-assisted anomaly detection, and retrieval-augmented analytics.",
        ],
        "tech": ["Python", "Apache Spark", "Apache Kafka", "Apache Airflow", "dbt", "DuckDB", "Parquet", "BigQuery", "Terraform", "GCP", "GitHub Actions"],
        "links": [("Repository", GH + "crypto-analytics-platform")],
    },
    {
        "slug": "ai-phone-assistant",
        "title": "AI Phone Assistant",
        "subtitle": "A voice agent that books barbershop appointments",
        "year": "2026", "category": "AI / Agents", "status": "Suisse IT Challenge A",
        "image": "/images/ai-phone-assistant.webp", "image_fit": "cover",
        "summary": "An AI phone assistant built on Suisse Line&rsquo;s voice-agent platform for Suisse IT&rsquo;s Challenge A. Callers check availability, book, find, and cancel appointments, and join a waitlist.",
        "highlights": ["7 live tools", "1,720 automated tests", "No double-bookings"],
        "problem": "A small barbershop needs phone bookings handled reliably, with one source of truth shared by the website, the staff dashboard, and the phone channel.",
        "built": [
            "A FastAPI booking backend that exposes seven live tools to the voice agent during calls.",
            "An atomic booking lock, verified with 12 simultaneous booking requests and with website and phone bookings at the same moment.",
            "Idempotent booking and cancellation, so the agent can safely retry after timeouts without creating duplicate appointments.",
            "A structured ok/error-code response contract, so the agent can always tell the caller what happened, plus a read-back confirmation step before any booking.",
            "A Smart Cancellation Waitlist: consent-first sign-up, freed slots offered oldest-first with time-limited offers, first confirmed booking wins, and 30-day data retention.",
            "Token-scoped routes and request-size limits, only the assistant service exposed through a Cloudflare tunnel, and no names or phone numbers in logs.",
        ],
        "impact": [
            "1,720 automated tests, including Hypothesis property tests, plus mutation checks that confirmed every safety rule is enforced.",
        ],
        "tech": ["Python", "FastAPI", "SQLite", "React", "Hypothesis", "Pytest", "Suisse Line AI voice agent", "Cloudflare Tunnel"],
        "links": [("Repository", GH + "ai-phone-assistant")],
    },
    {
        "slug": "ask-about-amir",
        "title": "Ask about Amir",
        "subtitle": "A grounded AI assistant that answers recruiters&rsquo; questions from my resume",
        "year": "2026", "category": "AI / Agents", "status": "Live",
        "image": "/images/ask-about-amir-poster.jpg", "image_fit": "contain",
        "video": {"src": "/images/ask-about-amir.mp4", "poster": "/images/ask-about-amir-poster.jpg"},
        "writeup": "/blog/ask-about-amir/",
        "summary": "An AI assistant on my portfolio that answers questions about my experience in a few seconds, using only facts from my resume, with a checked citation for every sentence.",
        "summary_3p": "An AI assistant on Amir&rsquo;s portfolio that answers questions about his experience in a few seconds, using only facts from his resume, with a checked citation for every sentence.",
        "highlights": ["324 resume facts", "Every sentence cited", "$0 / month"],
        "problem": "Recruiters skim a resume in seconds and rarely find the detail they&rsquo;re looking for. A chatbot could answer their questions, but an LLM that invents a skill or an employer is worse than no answer.",
        "built": [
            "Single source of truth: the Word master resume is converted into 324 short facts (kb.json), each tied to its source page, by the same Python build that generates the site and PDFs.",
            "Retrieval in the visitor&rsquo;s browser: all-MiniLM-L6-v2 (8-bit, Transformers.js) embeds the question and ranks facts by cosine similarity plus an IDF keyword bonus; keyword search answers while the model loads.",
            "Answers from Llama 3.3 70B on Cloudflare Workers AI, with GLM-4.7-flash as a fallback. The Worker receives only fact IDs, reads the facts itself, and asks for a 1&ndash;3 sentence answer that cites them.",
            "Guardrails in code: every sentence must cite a provided fact or it is deleted; personal questions (pay, age, family, beliefs, health, residency, contact) are refused by rule in both the browser and the Worker; prompt-injection text is ignored.",
            "Production details: per-IP rate limiting, origin and input checks, graceful fallback to quoted facts when the AI is unavailable, a loading skeleton, and an embed that follows the site&rsquo;s theme in 5 languages.",
        ],
        "impact": [
            "Answers recruiter questions in a few seconds with sources they can check, at $0 a month on free tiers.",
            "A miss on &lsquo;Which companies does he work at now?&rsquo; showed the design working: search picked past jobs, the model refused to guess, and the fix (always sending current-role facts) went into retrieval, not the prompt.",
            "13 Worker tests and a 21-question evaluation set, including questions it must refuse.",
        ],
        "tech": ["JavaScript", "Transformers.js", "all-MiniLM-L6-v2", "Cloudflare Workers", "Workers AI", "Llama 3.3 70B", "Hugging Face Spaces", "Python", "GitHub Pages", "GitHub Actions"],
        "links": [("Try it on amirzare.com", "https://amirzare.com/#ask"), ("Article on Medium", "https://medium.com/@amirzaredev/i-added-an-ai-to-my-portfolio-heres-how-i-stopped-it-from-making-things-up-f37db917a5f4?sharedUserId=amirzaredev"), ("Full assistant (Hugging Face)", "https://huggingface.co/spaces/amirzaredev/ask-about-amir"), ("Worker code", "https://github.com/mrprogrammingx/amir-zare.com/tree/main/ask-worker")],
    },
    {
        "slug": "job-hunter",
        "title": "Job Hunter",
        "subtitle": "A 7-agent AI job search platform",
        "year": "2026", "category": "AI / Agents", "status": "Open source",
        "image": "/images/job-hunter.webp", "image_fit": "contain",
        "summary": "A multi-agent job search platform where seven specialized AI agents find jobs, tailor applications, and prepare interviews, with every step streamed live.",
        "highlights": ["7 specialized agents", "Live SSE streaming", "JWT auth"],
        "problem": "Job searching involves many repetitive, research-heavy steps that each need a different kind of help.",
        "built": [
            "Seven agents for job discovery, resume tailoring, cover-letter generation, company research, outreach drafting, interview prep, and application tracking.",
            "A FastAPI backend and Next.js 14 frontend with JWT authentication and SSE streaming for real-time agent status.",
            "Agent orchestration, tool-calling, inter-agent communication, and async task execution, with SQLite/PostgreSQL persistence.",
        ],
        "impact": ["An end-to-end example of agentic system design, from orchestration to a live user interface."],
        "tech": ["Python", "FastAPI", "Next.js 14", "JWT", "SSE", "SQLite / PostgreSQL"],
        "links": [("Repository", GH + "job-hunter")],
    },
    {
        "slug": "gdg-yerevan-multi-agent-workshop",
        "title": "GDG Yerevan Multi-Agent Workshop",
        "subtitle": "Building multi-agent systems with Google ADK + A2A",
        "year": "2026", "category": "AI / Agents", "status": "Workshop participant, GDG Yerevan, June 2026",
        "image": "/images/gdg-workshop-room.webp", "image_fit": "cover",
        "summary_3p": "Amir took part in a hands-on GDG Yerevan workshop on multi-agent systems, where he built three independent AI agents with Google&rsquo;s Agent Development Kit for TypeScript, then an orchestrator that coordinates them over the A2A protocol.",
        "summary": "I took part in a hands-on GDG Yerevan workshop on multi-agent systems, where I built three independent AI agents with Google&rsquo;s Agent Development Kit for TypeScript, then an orchestrator that coordinates them over the A2A protocol.",
        "highlights": ["Google ADK for TypeScript", "A2A protocol", "Workshop participant"],
        "problem": "Multi-agent systems are easier to understand by building one: real agents, real data, and a way to see what each agent is doing.",
        "built": [
            "Built three independent agents for a fictional electronics retailer: inventory (catalog and stock), orders (order lookup and a 30-day return policy), and pricing (our prices plus a Google Search market-research sub-agent), each deployable as its own service.",
            "Built an orchestrator with no data of its own that wraps the three workers as remote A2A agents and resolves support cases end-to-end, such as &ldquo;customer 1042 wants to return their headphones and get something similar.&rdquo;",
            "Worked with the workshop&rsquo;s agent server and debug console, which showed every tool call and result, SSE chat, A2A endpoints (agent card, REST, JSON-RPC), and a seeded SQLite dataset.",
            "Checked my work against the workshop&rsquo;s deterministic tests, which need no API key.",
        ],
        "impact": ["Completed as a participant in the GDG Yerevan workshop in June 2026 at Yandex Armenia.",
                   "My working code for the three agents and the orchestrator is in the repository."],
        "tech": ["TypeScript", "Google ADK", "A2A protocol", "Gemini", "Node.js", "SQLite", "SSE"],
        "links": [("Repository", GH + "adk-cloud-workshop"), ("Community page", "/community/")],
    },
    {
        "slug": "voice-narrator",
        "title": "Voice Narrator",
        "subtitle": "Local voice cloning for tutorial production",
        "year": "2026", "category": "AI / Agents", "status": "Used for the YouTube course",
        "image": "/images/voice-narrator.webp", "image_fit": "top",
        "summary": "A fully local voice-cloning narration tool for programming tutorials, so there are no recurring fees and recordings never leave the machine.",
        "highlights": ["Runs fully local", "Two-stage pipeline", "Batch processing"],
        "problem": "Narrating weekly programming tutorials is time-consuming, and cloud voice tools cost money and send recordings to third parties.",
        "built": [
            "A two-stage pipeline, chosen after testing showed direct cloning gave inconsistent accents: the base TTS model speaks each sentence, then voice conversion re-voices it to match the reference recording.",
            "Batch processing (the model loads once, and one failing script doesn&rsquo;t stop the rest), config-driven defaults, a custom pronunciation dictionary, and MP3 export.",
            "A license check of the models, keeping the built-in AI-audio watermark on every output.",
        ],
        "impact": ["Narrates the lessons of the weekly Python course on YouTube."],
        "tech": ["Python", "Chatterbox TTS", "PyTorch", "Hugging Face", "ffmpeg"],
        "links": [("Repository", GH + "voice-cloner"), ("Video tutorial", "https://www.youtube.com/watch?v=PFXBDEE6dao")],
        "video": {"id": "PFXBDEE6dao", "duration": "PT11M12S", "length": "11:12", "upload": "2026-10-31T07:00:34-07:00", "thumb": "sddefault",
                  "title": "Build a FREE AI Voice Cloner on Your PC in 10 Minutes (Clone Any Voice)",
                  "desc": "Step-by-step tutorial: build a free, fully local AI voice cloner and narration tool on your own PC.",
                  "label": "Watch the tutorial"},
    },
    {
        "slug": "barbershop-queue",
        "title": "Barbershop Queue",
        "subtitle": "Booking and walk-in queue management",
        "year": "2026", "category": "Backend", "status": "Live demo",
        "image": "/images/barbershop-queue.webp", "image_fit": "contain-dark",
        "summary": "A full-stack booking and walk-in queue system: customers book or check in online, and admins get an email for each new check-in.",
        "highlights": ["Live demo", "React admin panel", "Dry-run email mode"],
        "problem": "A barbershop needs online booking and a fair walk-in queue without extra staff work.",
        "built": [
            "A FastAPI backend with SQLAlchemy (SQLite in development, ready for Postgres) for check-in, queue position, call-next, done, and no-show flows.",
            "A React admin panel (dashboard, history, customers, settings) protected by signed session-cookie authentication, plus a no-JavaScript check-in page as a fallback.",
            "An animated public marketing site (React, Tailwind, Framer Motion) with a booking form connected to the same API; the backend serves both the API and the built frontend.",
            "Switchable email providers (Resend or SendGrid) with a dry-run mode for development.",
        ],
        "impact": ["Deployed as a public live demo."],
        "tech": ["Python", "FastAPI", "SQLAlchemy", "Pydantic", "Jinja2", "React", "Vite", "Tailwind CSS", "Framer Motion", "Resend / SendGrid"],
        "links": [("Live demo", "https://barbershop-queue.onrender.com/"), ("Repository", GH + "barbershop-queue")],
    },
    {
        "slug": "laravel-queue-pipeline",
        "title": "Laravel Queue Pipeline",
        "subtitle": "Benchmarking sync vs. queued processing on 1M items",
        "year": "2025", "category": "Backend", "status": "Benchmark",
        "image": "/images/laravel-queue.webp", "image_fit": "cover",
        "summary": "A Laravel benchmarking system that compares synchronous and queue-based processing on large datasets, eliminating request timeouts.",
        "highlights": ["200K orders, 1M items", "8.4s &rarr; 1.2s responses", "No request timeouts"],
        "problem": "Generating invoices and PDFs for thousands of orders inside a web request causes slow responses and timeouts.",
        "built": [
            "Seeded high-volume datasets: 200,000 orders, 1,000,000 items, and 1,000 products.",
            "Invoice generation for thousands of orders, comparing Eloquent ORM and Query Builder approaches.",
            "Queue-based background processing with Redis and Laravel queue workers, monitored with Laravel Horizon.",
            "Asynchronous PDF generation with DomPDF.",
        ],
        "impact": ["Response time dropped from 8.4s to 1.2s, and request timeouts disappeared by moving work to background jobs."],
        "tech": ["PHP", "Laravel", "Redis", "Laravel Horizon", "DomPDF", "MySQL"],
        "links": [("Repository", GH + "Queue-sample")],
    },
    {
        "slug": "evidencehub",
        "title": "EvidenceHub",
        "subtitle": "MySQL performance and sharding, backed by benchmarks",
        "year": "2026", "category": "Data engineering", "status": "In progress",
        "image": "/images/evidencehub.webp", "image_fit": "top",
        "summary": "A reference data platform that migrates a deliberately poor legacy MySQL schema to an optimized, sharded design, where every performance claim is backed by a measured benchmark.",
        "highlights": ["p95 &lt; 50 ms SLOs", "4-shard MySQL 8", "20M-row dataset"],
        "problem": "Performance work is often based on assumptions; this project proves every improvement with numbers.",
        "built": [
            "A 4-shard MySQL 8 cluster with a catalog database and Redis in Docker Compose, plus a synthetic data generator that scales to 20M rows.",
            "8 mission-critical queries, each with a latency SLO (p95 under 50 ms for point and latest-N lookups), and a Locust + EXPLAIN ANALYZE benchmark harness that produced the baseline report.",
            "Strict engineering standards: mypy --strict, Ruff, Pytest/Hypothesis, GitHub Actions CI with full-history secret scanning, and architecture decision records.",
        ],
        "impact": ["Roadmap: online schema migration, shard routing and resharding, Kafka ingestion with a DLQ, a Redis-cached FastAPI layer, and a Spark/Iceberg warehouse orchestrated by Airflow."],
        "tech": ["Python 3.12", "MySQL 8", "Redis", "Docker Compose", "SQLAlchemy", "Alembic", "Locust", "Pytest", "GitHub Actions"],
        "links": [("Repository", GH + "EvidenceHub")],
    },
]

ABOUT = {
    "lead": "AI &amp; Data Engineer building data platforms and AI-powered products.",
    "intro": [
        "I&rsquo;m Amir Zare, an AI & Data Engineer based in Yerevan, Armenia, and the founder of "
        "<a href=\"https://usedatalayer.com\" target=\"_blank\" rel=\"noopener\">DataLayer</a>, an AI-powered analytics platform for e-commerce sellers.",
        "Over 7+ years I&rsquo;ve grown from enterprise backend engineering in PHP and Laravel to modern data platforms &mdash; Airflow, dbt, Kafka, Flink, BigQuery &mdash; and production AI systems. "
        "I design reliable, cost-efficient pipelines that move quickly from prototype to production, and I ship LLM applications with deterministic guardrails.",
    ],
    "focus": [
        ("Data platforms", "End-to-end ETL/ELT pipelines, streaming with Kafka and Flink, and orchestration with Apache Airflow and dbt."),
        ("Analytics engineering", "Data modeling, advanced SQL, dashboards, and rigorous A/B test analysis."),
        ("AI systems", "Production LLM applications, RAG, embeddings, and multi-agent workflows with guardrails in code."),
        ("Backend engineering", "APIs and services with FastAPI, Flask, and Laravel, built on clean architecture and tests."),
    ],
    "journey": [
        ("2019 &ndash; 2021", "Web Developer, Mahya Pardaz", "Built 15+ custom applications for municipal and enterprise clients with CakePHP, and mentored junior developers."),
        ("2021", "PHP Developer, Paziresh24", "Worked on backend systems for a high-traffic healthcare platform with 500K+ app downloads."),
        ("2021 &ndash; 2022", "Software Engineer, Ardakan Float Glass", "Built enterprise systems handling 200,000+ product records."),
        ("2022 &ndash; 2023", "Software Engineer, HireToDo", "Built GraphQL APIs and platform features for a hiring and payments platform."),
        ("2024 &ndash; now", "Founder, DataLayer", "Building an AI-powered analytics startup for e-commerce sellers."),
        ("2026 &ndash; now", "ML Mentor, TUMO Labs", "Mentoring machine learning students with hands-on support on their coursework and projects."),
    ],
    "datalayer": [
        "Ranked #2 in Data Analytics and #6 among software companies in Armenia by F6S, with a 5.0 rating.",
        "Applied for $170K+ in startup credits from Microsoft for Startups, Google for Startups, E2B, and DigitalOcean.",
        "Featured in <a href=\"https://tech.news.am/en/news/7656\" target=\"_blank\" rel=\"noopener\">NEWS.am Tech</a>; now leading pre-seed fundraising.",
    ],
    "education": [
        ("Meybod University", "Bachelor of Engineering, Computer Software Engineering (2018 &ndash; 2022)"),
        ("TUMO Labs", "Machine Learning (2026 &ndash; present): led a 4-student team training supervised and unsupervised models with scikit-learn, TensorFlow, and PyTorch."),
        ("EPAM Systems", "Data Software Engineering training (2025 &ndash; 2026)"),
    ],
    "certs": [
        "Building AI Agents with Multimodal Models &mdash; NVIDIA (2026)",
        "Claude Code in Action &mdash; Anthropic (2026)",
        "MongoDB: Relational to Document Model, AI-Powered Vector Search, and Building RAG Apps (2026)",
        "Data Engineering Zoomcamp &mdash; DataTalksClub (2026)",
        "Agentic AI on AWS &mdash; BeSA Program (2026)",
        "AWS Skills Centers: AI Practitioner &ndash; Foundations (2026)",
        "Apache Airflow 3 Fundamentals &mdash; Astronomer (2026)",
    ],
    "languages": ["Persian (native)", "English (full professional)", "German (elementary)", "Armenian (limited working proficiency)", "Russian (elementary)"],
}

COMMUNITY = {
    "teaching": [
        {
            "title": "Python Course on YouTube", "when": "Oct 2026 &ndash; present", "image": "/images/yt-python-version.webp",
            "text": "A weekly Python programming course with code for every lesson, narrated with my own local voice-cloning tool, plus videos about AI projects. "
                    "Latest video: <a href=\"https://www.youtube.com/watch?v=zKLMBSJcoj0\" target=\"_blank\" rel=\"noopener\">Stop Installing the Wrong Python Version</a>.",
            "links": [("Watch on YouTube", "https://www.youtube.com/@AmirZareDev"), ("Course code", GH + "python-course-youtube")],
        },
        {
            "title": "ML Mentor at TUMO Labs", "when": "Aug 2026 &ndash; present &middot; Yerevan", "image": None,
            "text": "Mentoring machine learning students at TUMO Labs, guiding them through the program with hands-on support on their coursework and projects, after leading a 4-student team through it myself.",
            "links": [],
        },
        {
            "title": "Hackathon: AI-Powered Job Assistant", "when": "June 2026 &middot; lablab.ai", "image": None,
            "text": "Built a multi-agent AI job assistant with a team in one week, covering opportunity discovery, resume tailoring, and application guidance. Sponsored by Featherless AI, BAND, and AI/ML API.",
            "links": [("Project repository", GH + "band-of-agents-hackathon")],
        },
    ],
    "events": [
        ("/images/event-pitch-stage.webp", "Pitching DataLayer", "2026", "Amir on stage with a microphone, pitching DataLayer in front of a slide and QR code"),
        ("/images/event-pitch-outdoor.webp", "DataLayer pitch, outdoors", "2026", "Amir speaking into a microphone at an outdoor startup event, pitching DataLayer"),
        ("/images/event-freedom.webp", "Freedom: The Moment of Opportunity", "2026", "Amir at the Freedom 'The Moment of Opportunity 2026' conference backdrop"),
        ("/images/event-gdg-workshop.webp", "GDG Yerevan workshop", "June 2026", "Amir engaged in the GDG Yerevan multi-agent workshop, seated among participants"),
        ("/images/event-candid.webp", "Yerevan tech meetup", "2026", "Amir listening to a talk at a tech meetup"),
        ("/images/event-datatech.webp", "DataTech Conf by Digitain", "2026", "Amir at DataTech Conf by Digitain"),
        ("/images/event-aicodesummit.webp", "AI Code Summit", "June 2026", "Amir at AI Code Summit, June 2026"),
        ("/images/event-audience.webp", "Community session", "2026", "Amir in the audience at a community session"),
        ("/images/event-siliconmtns.webp", "Silicon Mountains Expo", "2026", "Amir at the Silicon Mountains expo"),
        ("/images/event-expo.webp", "Tech Expo, Yerevan", "2026", "Amir at a technology expo hall in Yerevan"),
    ],
}


# llms.txt "Core skills" line (curated; not derived from the resume's skill lists)
CORE_SKILLS = ["Python", "SQL", "Apache Airflow", "dbt", "Kafka", "Flink", "Spark", "BigQuery", "DuckDB", "FastAPI",
               "Laravel", "RAG", "multi-agent systems", "A/B testing"]

# Short resume (resume.html?version=short -> Amir_Zare_Resume.pdf, max 3 pages at 10pt). Company names as in the Word master.
SHORT_RESUME = {
    "job_bullets": {"TUMO Labs": 1, "DataLayer": 4, "HireToDo": 3, "Ardakan Float Glass Company": 2, "Paziresh24": 1,
                    "Mahya Pardaz Company": 2},
    "job_bullets_default": 2,   # a job not listed above
    "project_bullets": 2,       # per ★ project, plus its Tech line
    "skills_per_line": 8,       # one line per skill category
    "certifications": 5,        # most recent, one line each
}
