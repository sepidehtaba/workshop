# Databricks notebook source
# MAGIC %md
# MAGIC # Developer Experience Workshop
# MAGIC ### Build a Live Via Rail Operations App with AI on Databricks
# MAGIC **Duration:** 1 hour 45 minutes
# MAGIC
# MAGIC **What you will build today:**
# MAGIC 1. Deploy the AI Dev Kit on Databricks, giving Genie Code superpowers
# MAGIC 2. Ask Genie Code to generate realistic Via Rail train data
# MAGIC 3. Ask Genie Code to build and deploy a live Streamlit app
# MAGIC 4. Add a Lakebase transactional database backend
# MAGIC 5. Hands-on: modify the app, add features, explore AI Playground
# MAGIC
# MAGIC > **The only code you will run manually is one setup cell in Section 2. Everything else is a conversation with AI.**
# MAGIC
# MAGIC **What you need:** A Databricks workspace (free edition works). If you do not have one, sign up at **databricks.com/try**.
# MAGIC
# MAGIC ### How to import this workshop into your workspace
# MAGIC 1. In your Databricks workspace, click **Workspace** in the left sidebar
# MAGIC 2. Navigate to your user folder
# MAGIC 3. Click the **...** menu (or right-click) and select **Import**
# MAGIC 4. Select **URL** and paste: `https://github.com/sepidehtaba/workshop`
# MAGIC 5. Click **Import**. This will import both notebooks into your workspace.
# MAGIC
# MAGIC ---

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 1: Introductions and Setup (10 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Today we are going to build a live operations dashboard for Via Rail, from zero to a deployed app, using only natural language. You talk to AI, it writes the code, creates the tables, builds the app, and deploys everything."*
# MAGIC >
# MAGIC > *"We will be using two AI interfaces built into Databricks: **Genie Code** and **AI Playground**. Let me quickly show you both."*
# MAGIC
# MAGIC ### Quick tour: Genie Code
# MAGIC > *"Genie Code is your AI coding assistant. You will find it in the left sidebar. It works in two modes: Chat for quick questions, and Agent mode where it can actually execute actions in your workspace, create tables, deploy apps, run SQL. We will be using Agent mode today."*
# MAGIC
# MAGIC ### Quick tour: AI Playground
# MAGIC > *"AI Playground is where you can chat with different LLMs, compare models side by side, and test prompts. Think of it as a sandbox for trying out foundation models. You can also use it to create model serving endpoints, which gives you an API endpoint for any model you want to use in your applications. We will explore this during the hands-on section."*
# MAGIC
# MAGIC ### Participant setup checklist
# MAGIC - [ ] Logged into a Databricks workspace
# MAGIC - [ ] Can see the left sidebar (Workspace, Compute, etc.)
# MAGIC - [ ] Can open Genie Code from the sidebar
# MAGIC - [ ] Can open AI Playground from the sidebar
# MAGIC - [ ] Have a catalog you can write to (on free edition: `main` catalog, `default` schema)
# MAGIC
# MAGIC ### Free edition notes
# MAGIC - Free edition includes: serverless compute, Unity Catalog, Genie Code, AI Playground, Databricks Apps, Lakebase
# MAGIC - Default catalog: `main`, default schema: `default`
# MAGIC - Serverless compute starts automatically, no cluster setup needed

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 2: Deploy AI Dev Kit on Databricks (15 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Before we start building, let's talk about what Genie Code can already do. Out of the box, Genie Code is not just a chatbot. It comes with built-in MCP tools, Model Context Protocol, that let it actually interact with your workspace. It can create tables, run SQL, deploy apps, provision databases, manage clusters, all natively. MCP is the open standard that lets AI agents use tools, and Genie Code ships with a rich set of Databricks MCP tools built right in."*
# MAGIC >
# MAGIC > *"The AI Dev Kit takes this further. It is an open-source toolkit with three main components. First, skills: 35 markdown documents that teach Genie Code Databricks-specific patterns like how to build Spark declarative pipelines, set up Unity Catalog governance, create Lakebase databases, deploy Databricks Apps, and more. Second, an MCP server that exposes 75+ executable tools for AI assistants. Third, a Visual Builder App, a full chat-based web UI you can deploy on Databricks."*
# MAGIC >
# MAGIC > *"Today we are installing the skills component into Genie Code. If you want MCP tools in AI Playground as well, you can deploy the Builder App with the --enable-mcp flag, but that is a more advanced setup we will not cover today."*
# MAGIC
# MAGIC ### AI Dev Kit: Installation Options
# MAGIC
# MAGIC | Option | What it does | Best for |
# MAGIC |--------|-------------|----------|
# MAGIC | **Install AI Dev Kit** | Full quick-start install into your project folder | Getting started fast with everything |
# MAGIC | **Visual Builder App** | Deploys a web-based UI for Databricks development | Teams that prefer a visual interface |
# MAGIC | **Builder App + MCP** | Combines the Visual Builder UI with an MCP server (`--enable-mcp`). App name must start with `mcp-` for Genie Code discovery | Using both the builder UI and MCP tools together |
# MAGIC | **Core Library** | Python library (`pip install`) for building custom integrations | Developers building with LangChain, OpenAI, or other frameworks |
# MAGIC | **Genie Code Skills** | Installs skills directly into Genie Code | Making Genie Code smarter at Databricks tasks (what we use today!) |
# MAGIC | **MCP Tools Only** | Registers executable MCP tools without guidance/patterns | Advanced users who just want raw tool access |
# MAGIC
# MAGIC ### What we are installing today
# MAGIC
# MAGIC > *"For this workshop, we are installing **Genie Code Skills**, the 35 skill documents that get uploaded directly into your workspace. These skills teach Genie Code the Databricks-specific patterns: how to properly generate data, build apps, configure Lakebase, and more. Think of it as giving Genie Code a Databricks solution architect's knowledge."*

# COMMAND ----------

# MAGIC %md
# MAGIC ### Install Genie Code Skills into your workspace
# MAGIC This is the only cell you run manually in this workshop. It downloads the skill files from GitHub and uploads them to your workspace using the Databricks SDK. Works on any compute including serverless, no CLI needed.
# MAGIC
# MAGIC > *"This notebook uses the official AI Dev Kit installer ([install_genie_code_skills.py](https://github.com/databricks-solutions/ai-dev-kit/blob/main/databricks-skills/install_genie_code_skills.py)). It auto-discovers all available skills from GitHub and uploads them to your workspace."*

# COMMAND ----------

# MAGIC %run ./install_genie_code_skills

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify it worked
# MAGIC 1. Open **Genie Code** from the left sidebar
# MAGIC 2. Make sure you are in **Agent** mode (check the dropdown)
# MAGIC 3. Click the **@** icon and look for **Skills**
# MAGIC 4. You should see the installed skills listed
# MAGIC
# MAGIC > *"Everyone see the skills listed? Great. From this point on, we are not coming back to this notebook. Everything happens in Genie Code."*

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 3: Generate Via Rail Data with Genie Code (20 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"We need realistic train data: routes, stops, delays, passengers. Instead of writing SQL or Python ourselves, we will ask Genie Code to do it all. Watch what happens."*
# MAGIC
# MAGIC ### Open Genie Code and use these prompts
# MAGIC Everything below is a prompt you copy into Genie Code. Genie Code will write and execute everything for you.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 1: Create the routes table**
# MAGIC
# MAGIC ```
# MAGIC Create a Unity Catalog table called main.default.via_rail_routes with realistic Via Rail Canada data.
# MAGIC
# MAGIC Include these columns:
# MAGIC - route_id (string, like "VIA-001")
# MAGIC - route_name (string, use real Via Rail corridor names: "Quebec City to Windsor Corridor", "Ottawa to Montreal", "Toronto to Ottawa", "Montreal to Halifax (Ocean)", "Toronto to Vancouver (Canadian)", "Winnipeg to Churchill")
# MAGIC - origin_station (string, 3-letter code like TOR, MTL, OTT, QBC, VAN, WPG, HFX, CHU)
# MAGIC - destination_station (string)
# MAGIC - distance_km (int, use realistic distances)
# MAGIC - scheduled_duration_hours (float, realistic for each route)
# MAGIC - service_class (string: "Economy", "Business", "Sleeper", "Prestige")
# MAGIC - frequency_per_week (int)
# MAGIC
# MAGIC Generate at least 1000 rows. Cover all routes with all service classes, multiple frequency variations, and both directions (e.g., Toronto to Montreal AND Montreal to Toronto). Include intermediate stops as separate route entries (e.g., Kingston, Cobourg, Belleville on the corridor). Add seasonal routes and limited-service routes to reach the row count.
# MAGIC ```
# MAGIC
# MAGIC > *Talk track while Genie works: "Notice it is using the tools to actually execute SQL in your workspace. It is not just generating code, it is running it."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 2: Create the trips and delays table**
# MAGIC
# MAGIC ```
# MAGIC Now create a table main.default.via_rail_trips with 10,000 rows of synthetic trip data for the last 90 days.
# MAGIC
# MAGIC Columns:
# MAGIC - trip_id (string, like "VR20260420-033-0001")
# MAGIC - trip_date (date, spread across last 90 days)
# MAGIC - route_id (foreign key to via_rail_routes)
# MAGIC - train_number (int, use realistic Via Rail numbers: 22, 33, 40, 50, 52, 60, 62, 64, 68, 1, 2, 14, 15)
# MAGIC - origin_station (string)
# MAGIC - destination_station (string)
# MAGIC - scheduled_departure (timestamp)
# MAGIC - actual_departure (timestamp, sometimes delayed)
# MAGIC - delay_minutes (int, most trips 0-10 min, some 15-45, rare 60+)
# MAGIC - delay_reason (string: "Weather", "Track/infrastructure", "Equipment", "Crew availability", "Freight traffic", "Passenger assistance", NULL for on-time)
# MAGIC - status (string: "On time" if delay<5, "Minor delay" if 5-29, "Delayed" if 30+)
# MAGIC - passengers_onboard (int, 80-520 depending on route)
# MAGIC - corridor (string, matching the route)
# MAGIC
# MAGIC Make the delay distribution realistic: about 70% on time, 20% minor delays, 10% significant delays.
# MAGIC Weather and freight traffic should be the most common delay reasons.
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 3: Validate the data**
# MAGIC
# MAGIC ```
# MAGIC Show me a summary of the via_rail_trips table:
# MAGIC - total trips by status
# MAGIC - average delay by corridor
# MAGIC - top 3 delay reasons
# MAGIC - date range covered
# MAGIC ```
# MAGIC
# MAGIC > *Talk track: "In three prompts, we have a full dataset. Real corridors, realistic delay distributions, proper foreign keys. Let's now build something visual on top of it."*

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 4: Build and Deploy a Databricks App with Genie Code (25 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Now the exciting part. We are going to ask Genie Code to build a full Streamlit dashboard and deploy it as a Databricks App, a real URL anyone can access. One conversation, zero manual coding."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 4: Build and deploy the app**
# MAGIC
# MAGIC ```
# MAGIC Build me a Databricks App using Streamlit that shows a Via Rail operations dashboard.
# MAGIC
# MAGIC The app should:
# MAGIC 1. Query data from main.default.via_rail_trips and main.default.via_rail_routes using Databricks SQL
# MAGIC 2. Show 4 KPI metrics at the top: total trips, on-time percentage, total delay minutes, average delay
# MAGIC 3. Show a data table of recent trips sorted by date
# MAGIC 4. Show a bar chart of total delay minutes by corridor
# MAGIC 5. Show a donut/pie chart of delay reasons
# MAGIC 6. Show a heatmap of corridor vs delay reason
# MAGIC
# MAGIC Style it with Via Rail branding:
# MAGIC - Primary blue: #003DA5
# MAGIC - Accent yellow: #FFD200
# MAGIC - Light background: #F4F6FB
# MAGIC - Title: "VIA Rail Corridor Operations"
# MAGIC - Add a subtitle: "Synthetic demonstration dashboard, not affiliated with VIA Rail Canada"
# MAGIC
# MAGIC Use plotly for charts. Use the databricks-sql-connector to query data (not in-memory synthetic data).
# MAGIC
# MAGIC Deploy it as a Databricks App.
# MAGIC ```
# MAGIC
# MAGIC > *Talk track while it builds: "Genie Code is writing the app.py, requirements.txt, app.yaml, the full app structure. Then it will use the tools to upload these files and deploy the app. Watch the tools panel."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 5 (optional): Add the Via Rail logo**
# MAGIC
# MAGIC ```
# MAGIC Add the Via Rail logo to the app. Use the simplified Via Rail wordmark SVG from Wikimedia Commons (public domain / simple geometric shapes). Embed it inline in the Streamlit app.
# MAGIC
# MAGIC Display it at the top left, next to the title. Use st.image or embed it as HTML.
# MAGIC The logo should be about 120px wide. Redeploy the app.
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 6: Check the deployment**
# MAGIC
# MAGIC ```
# MAGIC What is the URL for the deployed app? Is it running?
# MAGIC ```
# MAGIC
# MAGIC ### Demo moment
# MAGIC - Open the app URL in a new tab
# MAGIC - Show it is live, pulling real data from the tables we just created
# MAGIC - Refresh to show it queries fresh data each time
# MAGIC
# MAGIC > *"From an English prompt to a live web app. The app is querying your Unity Catalog tables in real time. Anyone with workspace access can see it."*

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 5: Add Lakebase as the Backend Database (15 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Right now our app reads from Unity Catalog tables, which is great for analytics. But what if this were a real operations app that needs fast reads, writes, and transactional consistency? That is what Lakebase is for."*
# MAGIC >
# MAGIC > *"Lakebase is a fully managed PostgreSQL-compatible database built into Databricks. It gives you low-latency transactional queries, perfect for powering live applications. And we can set it all up through Genie Code."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 7: Create a Lakebase instance**
# MAGIC
# MAGIC ```
# MAGIC Create a Lakebase Provisioned instance in my workspace for the Via Rail operations app.
# MAGIC
# MAGIC - Name the instance "via-rail-ops"
# MAGIC - Use capacity CU_1
# MAGIC
# MAGIC Once the instance is running, connect to it and create these two tables:
# MAGIC
# MAGIC 1. A "routes" table with the same schema as main.default.via_rail_routes
# MAGIC 2. A "trips" table with the same schema as main.default.via_rail_trips
# MAGIC
# MAGIC Copy the data from the Unity Catalog tables into the Lakebase PostgreSQL tables.
# MAGIC ```
# MAGIC
# MAGIC > *Talk track while Genie works: "Genie Code is provisioning a real PostgreSQL-compatible database inside Databricks. No external services, no connection strings to manage. It lives right in your workspace and you can optionally register it with Unity Catalog for governance."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 8: Verify Lakebase data**
# MAGIC
# MAGIC ```
# MAGIC Query the Lakebase via-rail-ops instance:
# MAGIC - Count the rows in the routes table
# MAGIC - Count the rows in the trips table
# MAGIC - Show me 5 sample rows from trips
# MAGIC - Confirm the database is running and accessible
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 9: Reconnect the app to Lakebase**
# MAGIC
# MAGIC ```
# MAGIC Update the Via Rail Databricks App to read data from the Lakebase instance (via-rail-ops) instead of the Unity Catalog tables.
# MAGIC
# MAGIC Use the Lakebase PostgreSQL connection to query the routes and trips tables.
# MAGIC Keep all the same visualizations, KPIs, and styling.
# MAGIC Redeploy the app.
# MAGIC ```
# MAGIC
# MAGIC > *Talk track: "Same app, same dashboard, but now backed by a transactional database. The app reads from Lakebase with low-latency PostgreSQL queries. You could add write operations too, like a form to report new delays, and Lakebase would handle it."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Prompt 10: Confirm the app is live on Lakebase**
# MAGIC
# MAGIC ```
# MAGIC Is the Via Rail app running? Open it and confirm it is showing data from Lakebase.
# MAGIC ```
# MAGIC
# MAGIC > *"Let's open the app again. Same URL, same look, but under the hood it is now reading from Lakebase. We went from analytics tables to a real transactional database, all through Genie Code."*

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 6: Hands-on - Modify, Explore, and Query (20 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Your turn. Pick one of these challenges, or make up your own. Use Genie Code to modify the app, or try out AI Playground. Just describe what you want in plain English."*
# MAGIC
# MAGIC ### Challenge menu (pick one or more)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Easy: Add a filter to the app (Genie Code)**
# MAGIC ```
# MAGIC Add a sidebar filter to the Via Rail app that lets users select a specific corridor.
# MAGIC All charts and metrics should update based on the selection.
# MAGIC Include an "All corridors" option as default.
# MAGIC Redeploy the app.
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Easy: Explore AI Playground and create a model serving endpoint**
# MAGIC
# MAGIC Open **AI Playground** from the left sidebar. Try chatting with different foundation models, compare their responses side by side. Then create a model serving endpoint:
# MAGIC
# MAGIC 1. Pick a model you like (e.g., Meta Llama, DBRX, Mixtral)
# MAGIC 2. Test it with a few prompts related to the Via Rail data:
# MAGIC    - *"Write a SQL query to find the top 5 corridors with the most delays"*
# MAGIC    - *"Explain what factors typically cause train delays in Canadian rail operations"*
# MAGIC 3. Click **Create serving endpoint** to deploy it as an API endpoint
# MAGIC 4. Once deployed, you have a REST API you can call from any application
# MAGIC
# MAGIC > *Talk track: "AI Playground lets you test models interactively before committing to one. When you find a model that works for your use case, you can deploy it as a serving endpoint with one click. That gives you an API endpoint you can integrate into apps, pipelines, or automation."*
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Medium: Add a new visualization (Genie Code)**
# MAGIC ```
# MAGIC Add a line chart to the Via Rail app showing the daily on-time percentage trend
# MAGIC over the last 30 days. Include a horizontal reference line at 80% as the target.
# MAGIC Redeploy the app.
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Advanced: Add a write-back form (Genie Code)**
# MAGIC ```
# MAGIC Add a section to the Via Rail app with a form that lets users report a new delay.
# MAGIC Fields: train number, corridor, delay minutes, delay reason, date.
# MAGIC When submitted, insert the record into the Lakebase trips table.
# MAGIC Show a success message and refresh the dashboard.
# MAGIC Redeploy the app.
# MAGIC ```
# MAGIC
# MAGIC ### Facilitator tips
# MAGIC - Walk around, help anyone stuck on auth or permissions
# MAGIC - Common issue on free edition: make sure they are using `main.default` as catalog.schema
# MAGIC - If app deploy fails: check that Databricks Apps is enabled (it is by default on free edition)
# MAGIC - For AI Playground: if model serving endpoint creation fails, they may need workspace admin permissions
# MAGIC - Encourage people to share their screen when they get something cool working

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 7: Wrap-up and Next Steps (5 min)
# MAGIC
# MAGIC ### Talk track
# MAGIC > *"Let's recap what we just did in under two hours:"*
# MAGIC > - *"Deployed the AI Dev Kit skills, giving Genie Code Databricks-specific knowledge"*
# MAGIC > - *"Generated a realistic dataset with natural language, no SQL writing"*
# MAGIC > - *"Built and deployed a branded Streamlit app, no manual coding"*
# MAGIC > - *"Provisioned a Lakebase database and migrated the app to use it"*
# MAGIC > - *"Explored AI Playground and created model serving endpoints"*
# MAGIC > - *"Modified the app live using only Genie Code"*
# MAGIC >
# MAGIC > *"The only code we ran manually was one setup cell. Everything else was a conversation with AI. That is the power of AI-assisted development on Databricks."*
# MAGIC
# MAGIC ### What to explore next
# MAGIC - **Genie Spaces:** Create a natural-language interface for business users to query your data
# MAGIC - **AI Playground:** Test different models, compare responses, prototype tool-calling agents
# MAGIC - **Databricks Apps:** Deploy more complex apps, add authentication, connect to ML models
# MAGIC - **Lakebase:** Add a transactional PostgreSQL backend for low-latency reads and writes
# MAGIC - **Lakeflow:** Build production data pipelines from the tables you prototyped today
# MAGIC - **AI Dev Kit Builder App:** Deploy the full Visual Builder with MCP server for your team
# MAGIC
# MAGIC ### Resources
# MAGIC - Databricks free edition: https://databricks.com/try
# MAGIC - AI Dev Kit: https://github.com/databricks-solutions/ai-dev-kit
# MAGIC - Databricks Apps docs: https://docs.databricks.com/en/dev-tools/databricks-apps/
# MAGIC - Lakebase docs: https://docs.databricks.com/en/lakebase/
# MAGIC - MCP on Databricks: https://docs.databricks.com/aws/en/generative-ai/mcp
# MAGIC - Genie Code: available in your workspace left sidebar
# MAGIC - AI Playground: available in your workspace left sidebar

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Appendix: Timing Guide
# MAGIC
# MAGIC | Section | Duration | Cumulative |
# MAGIC |---------|----------|------------|
# MAGIC | 1. Introductions and Setup | 10 min | 0:10 |
# MAGIC | 2. Deploy AI Dev Kit on Databricks | 15 min | 0:25 |
# MAGIC | 3. Generate data with Genie Code | 20 min | 0:45 |
# MAGIC | 4. Build and deploy app with Genie Code | 25 min | 1:10 |
# MAGIC | 5. Add Lakebase backend | 15 min | 1:25 |
# MAGIC | 6. Hands-on: modify, explore, query | 15 min | 1:40 |
# MAGIC | 7. Wrap-up | 5 min | 1:45 |
# MAGIC
# MAGIC **Total: 1 hour 45 minutes**

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Appendix: Troubleshooting Quick Reference
# MAGIC
# MAGIC | Issue | Fix |
# MAGIC |-------|-----|
# MAGIC | "Catalog not found" | Use `main.default`, the free edition default catalog |
# MAGIC | AI Dev Kit install fails | The installer uses the Databricks SDK. Make sure you are attached to compute (serverless works). If you hit GitHub rate limits, wait a minute and rerun |
# MAGIC | Skills not showing in Genie Code | Make sure you are in **Agent** mode. Close and reopen Genie Code. Check @ > Skills |
# MAGIC | Model serving endpoint creation fails | May require workspace admin permissions. On free edition, Foundation Model APIs are included |
# MAGIC | App deploy fails | Check Compute > Apps in sidebar, ensure Apps is available in your workspace |
# MAGIC | "Permission denied" on table | On free edition you own `main.default`. If using a shared workspace, create a personal schema: `CREATE SCHEMA main.your_name` |
# MAGIC | Genie Code generates code but does not run it | Prompt it: "Now execute this" or "Run it" |
# MAGIC | App shows no data | Ask Genie Code: "show me the tables in main.default" |
# MAGIC | AI Playground model not responding | Try a different model. Some models may not be available in all regions |
# MAGIC | Lakebase instance not ready | Ask Genie Code: "What is the status of the via-rail-ops Lakebase instance?" |
# MAGIC | App cannot connect to Lakebase | Ask Genie Code: "Show me the Lakebase connection details for via-rail-ops and fix the app connection" |

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Appendix: All Prompts Quick Reference
# MAGIC
# MAGIC Use this as a cheat sheet during the workshop. Each prompt is numbered to match the sections above.
# MAGIC
# MAGIC | # | Where | What it does |
# MAGIC |---|-------|-------------|
# MAGIC | 1 | Genie Code | Create via_rail_routes table with 1000+ rows of corridors, stations, distances |
# MAGIC | 2 | Genie Code | Create via_rail_trips table with 10,000 rows of trip/delay data |
# MAGIC | 3 | Genie Code | Validate: trip counts, delay averages, date range |
# MAGIC | 4 | Genie Code | Build Streamlit dashboard with KPIs, charts, Via Rail branding, deploy it |
# MAGIC | 5 | Genie Code | (Optional) Add Via Rail logo |
# MAGIC | 6 | Genie Code | Check deployment URL and status |
# MAGIC | 7 | Genie Code | Provision Lakebase instance, create tables, copy data |
# MAGIC | 8 | Genie Code | Verify Lakebase data and connectivity |
# MAGIC | 9 | Genie Code | Update app to read from Lakebase, redeploy |
# MAGIC | 10 | Genie Code | Confirm app is live on Lakebase |
# MAGIC | -- | **Hands-on** | -- |
# MAGIC | A | Genie Code | Add corridor filter to the app |
# MAGIC | B | AI Playground | Test models, create a model serving endpoint |
# MAGIC | C | Genie Code | Add on-time trend line chart |
# MAGIC | D | Genie Code | Add write-back form for new delays |
