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
# MAGIC ## Section 1: Introductions and Setup
# MAGIC
# MAGIC **Genie Code** is your AI coding assistant. You will find it in the left sidebar. It works in two modes: Chat for quick questions, and Agent mode where it can actually execute actions in your workspace, create tables, deploy apps, run SQL. We will be using Agent mode today.
# MAGIC
# MAGIC **AI Playground** is where you can chat with different LLMs, compare models side by side, and test prompts. You can also use it to create model serving endpoints, which gives you an API endpoint for any model you want to use in your applications.
# MAGIC
# MAGIC ### Checklist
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
# MAGIC ## Section 2: Install AI Dev Kit
# MAGIC
# MAGIC Out of the box, Genie Code comes with built-in MCP tools (Model Context Protocol) that let it interact with your workspace: create tables, run SQL, deploy apps, provision databases. MCP is the open standard that lets AI agents use tools.
# MAGIC
# MAGIC The [AI Dev Kit](https://github.com/databricks-solutions/ai-dev-kit) is an open-source toolkit with three main components:
# MAGIC 1. **Skills**: 35 markdown documents that teach Genie Code Databricks-specific patterns (pipelines, Unity Catalog, Lakebase, Apps, and more)
# MAGIC 2. **MCP server**: 75+ executable tools for AI assistants like Claude Code or Cursor
# MAGIC 3. **Visual Builder App**: a chat-based web UI you can deploy on Databricks
# MAGIC
# MAGIC Today we are installing the **skills** component. Run the cell below to install them into your workspace.

# COMMAND ----------

# MAGIC %run ./install_genie_code_skills

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify it worked
# MAGIC 1. Open **Genie Code** from the left sidebar
# MAGIC 2. Make sure you are in **Agent** mode (check the dropdown)
# MAGIC 3. Click the **@** icon and look for **Skills**
# MAGIC 4. You should see the installed skills listed

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 3: Generate Via Rail Data
# MAGIC
# MAGIC We need realistic train data: routes, stops, delays, passengers. Instead of writing SQL or Python ourselves, we will ask Genie Code to do it all.
# MAGIC
# MAGIC Open **Genie Code** and use the prompts below. Copy each prompt into Genie Code and let it do the work.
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

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 4: Build and Deploy a Databricks App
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
# MAGIC Open the app URL in a new tab to see your live dashboard.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 5: Add Lakebase as the Backend Database
# MAGIC
# MAGIC Right now our app reads from Unity Catalog tables, which is great for analytics. But what if this were a real operations app that needs fast reads, writes, and transactional consistency? That is what Lakebase is for.
# MAGIC
# MAGIC Lakebase is a fully managed PostgreSQL-compatible database built into Databricks. It gives you low-latency transactional queries, perfect for powering live applications. We can set it all up through Genie Code.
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
# MAGIC ---
# MAGIC
# MAGIC **Prompt 10: Confirm the app is live on Lakebase**
# MAGIC
# MAGIC ```
# MAGIC Is the Via Rail app running? Open it and confirm it is showing data from Lakebase.
# MAGIC ```

# COMMAND ----------

# MAGIC %md
# MAGIC ## Section 6: Hands-on Challenges
# MAGIC
# MAGIC Pick one or more of these challenges, or make up your own!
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
# MAGIC 2. Test it with a few prompts:
# MAGIC    - *"Write a SQL query to find the top 5 corridors with the most delays"*
# MAGIC    - *"Explain what factors typically cause train delays in Canadian rail operations"*
# MAGIC 3. Click **Create serving endpoint** to deploy it as an API endpoint
# MAGIC 4. Once deployed, you have a REST API you can call from any application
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

# COMMAND ----------

# MAGIC %md
# MAGIC ## Resources
# MAGIC - Databricks free edition: https://databricks.com/try
# MAGIC - AI Dev Kit: https://github.com/databricks-solutions/ai-dev-kit
# MAGIC - Databricks Apps docs: https://docs.databricks.com/en/dev-tools/databricks-apps/
# MAGIC - Lakebase docs: https://docs.databricks.com/en/lakebase/
# MAGIC - MCP on Databricks: https://docs.databricks.com/aws/en/generative-ai/mcp

# COMMAND ----------

# MAGIC %md
# MAGIC ## Troubleshooting
# MAGIC
# MAGIC | Issue | Fix |
# MAGIC |-------|-----|
# MAGIC | "Catalog not found" | Use `main.default`, the free edition default catalog |
# MAGIC | AI Dev Kit install fails | Make sure you are attached to compute (serverless works). If you hit GitHub rate limits, wait a minute and rerun |
# MAGIC | Skills not showing in Genie Code | Make sure you are in **Agent** mode. Close and reopen Genie Code. Check @ > Skills |
# MAGIC | App deploy fails | Check Compute > Apps in sidebar, ensure Apps is available in your workspace |
# MAGIC | "Permission denied" on table | On free edition you own `main.default`. If using a shared workspace, create a personal schema: `CREATE SCHEMA main.your_name` |
# MAGIC | Genie Code generates code but does not run it | Prompt it: "Now execute this" or "Run it" |
# MAGIC | App shows no data | Ask Genie Code: "show me the tables in main.default" |
# MAGIC | Lakebase instance not ready | Ask Genie Code: "What is the status of the via-rail-ops Lakebase instance?" |
# MAGIC | App cannot connect to Lakebase | Ask Genie Code: "Show me the Lakebase connection details for via-rail-ops and fix the app connection" |
