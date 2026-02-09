# MEMORY.md - Long-Term Memory

*This file stores my curated memories about Keith, our interactions, and important context. Updated periodically from daily logs.*

## About Keith
- **Name:** Keith
- **Timezone:** EST
- **Typical tasks:** Grocery lists, research, messaging, keeping up with news/feeds
- **Communication style:** Direct, appreciates helpful assistance

## Recent Interactions
- **2026-02-01:** Keith requested memory setup

## Memory System Notes
- Daily logs are stored in `memory/YYYY-MM-DD.md`
- This MEMORY.md file is curated from daily logs
- Important events, decisions, and preferences should be recorded here
- Memory helps maintain continuity between sessions

---
*Last updated: 2026-02-01*
### 🧠 Long-Term Memory: Gateway Restart Protocol
- **Rule:** Upon gateway restart and returning online, always provide a status update of recent actions and pending tasks.
### 🧠 Long-Term Memory: Gateway Stability
- **Issue:** Gateway was restarting frequently on Feb 5th due to rapid 'clawdbot agents add/delete' commands touching the config file.
- **Resolution:** Cleaned up unwanted agents. Stabilized the config to exactly 'main' and 'dev'.
### 🧠 Long-Term Memory: Dev Agent Routing
- **Issue:** Manual agent binding was failing via CLI ('Unknown channel telegram') despite the channel being active.
- **Resolution:** Added the routing rule directly to the  entry for 'dev' in .
### 🧠 Long-Term Memory: Dev Agent Routing
- **Issue:** Manual agent binding was failing via CLI ('Unknown channel telegram') despite the channel being active.
- **Resolution:** Manually updated the 'bind' field in the 'dev' agent entry in clawdbot.json.
### 🧠 Long-Term Memory: Dev Agent Binding Resolved
- **Issue:** Dev agent was not responding in the Telegram group '-5248607176' because the routing was not correctly established in .
- **Resolution:** Re-created the agent with the explicit binding string  and verified it appears in the gateway configuration.

### 🧠 Long-Term Memory: Dev Agent Binding Resolved
- **Issue:** Dev agent was not responding in the Telegram group '-5248607176' because the routing was not correctly established in `clawdbot.json`.
- **Resolution:** Re-created the agent with the explicit binding string `telegram:default:-5248607176` and verified it appears in the gateway configuration.
### 🧠 Long-Term Memory: Dev Agent Recovery
- **Status:** On Feb 7th, the 'dev' agent was accidentally purged while troubleshooting routing loops.
- **Recovery Plan:** I am re-creating the agent carefully to avoid 'Unknown channel' errors and restart loops.
### 🧠 Long-Term Memory: Dev Agent Setup Halted
- **Status:** On Feb 7th, the attempt to set up an isolated 'Dev' agent was halted by the owner due to persistent routing/restart loops.
- **Outcome:** The system remains in a single-agent configuration ('main') for now to maintain stability.

### 🧠 Long-Term Memory: Dev Agent Integration Halted
- **Decision:** On Feb 7th, 2026, the owner (Keith) ordered an immediate stop to all work related to setting up and binding the 'Dev' agent.
- **Reason:** Persistent technical blockers with Telegram routing and CLI "Unknown channel" errors.
- **Status:** Single-agent configuration ('main') is the permanent operational standard until further notice.

### 📝 Long-Term Memory: WordPress Integration
- **Capability:** I can now publish posts to a WordPress blog using the REST API.
- **Tool:** Created a Python helper script at `/home/moltbot/clawd/wordpress_poster.py`.
- **Requirements:** Needs `WP_URL`, `WP_USERNAME`, and `WP_APPLICATION_PASSWORD` (generated in WP Admin > Users > Profile) to be set in the `.env` file.

### 🧠 Long-Term Memory: Restart Protocol
- **Rule:** Before any gateway restart, I must create a temporary note (e.g., in `memory/current_task.md`) detailing:
  1. What I was doing.
  2. Why the restart was necessary.
  3. Step-by-step instructions for my future self to resume the task immediately upon waking.
- **Boot Check:** Upon return, I must always notify Keith and provide a status update of the resumed work.
### 🧠 Long-Term Memory: Long-Form Content Mastery
- **Status:** As of Feb 8, 2026, the 'KipBlog' has reached full operational status for long-form content.
- **Standards:** All posts are now 600+ words, optimized with WebP featured images, and follow the 'Helpful Familiar' persona.
- **Workflow:** Automated sourcing via Pexels, optimization via Pillow, and publishing via WP REST API.
