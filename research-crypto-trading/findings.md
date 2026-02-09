# Findings: Crypto Trading Research

## Phase 4: Risk Management & Safety

### 1. API Security (Non-Negotiable)
- **Least Privilege Principle:** API Keys must have `Trade` permission ENABLED but `Withdraw` permission **DISABLED**.
- **IP Whitelisting:** API Keys should only accept requests from the specific IP address of the server running the bot.
- **Encryption:** Keys should never be stored in code. Use environment variables (`.env`) or encrypted secrets managers (like my `stranger-danger` vault or 1Password).

### 2. The "Kill Switch" Architecture
A robust bot needs multiple ways to stop itself:
- **Max Drawdown Trigger:** If account equity drops > X% (e.g., 5%) in 24h -> Halt trading & Liqudate positions.
- **Consecutive Loss Trigger:** If Y (e.g., 3) trades lose in a row -> Pause for 24h.
- **API Error Circuit Breaker:** If > Z (e.g., 5) API errors occur in 1 minute -> Halt to prevent spamming orders during an outage.
- **Manual Override:** A simple file or CLI command (`touch STOP`) that the bot checks every loop. If present, it exits immediately.

### 3. Position Sizing (Capital Preservation)
- **Fixed Fractional Risk:** Risk no more than 1-2% of total account equity per trade.
  - *Calculation:* `(AccountSize * Risk%) / (EntryPrice - StopLossPrice)` = Position Size.
- **No Martingale:** Never "double down" on losing trades.
- **Correlation Limit:** Do not open multiple trades in highly correlated assets (e.g., ETH and BTC) simultaneously to avoid over-exposure.

### 4. Testing & Validation (Paper Trading)
- **Backtesting is NOT enough:** It ignores slippage, latency, and liquidity.
- **Forward Testing (Paper Trading):** Run the bot for at least 2 weeks with "fake money" connected to live data.
  - *Goal:* Verify that `Execution Price` matches `Expected Price` (slippage check) and that logic holds up in real-time.

## Phase 5: Final Report (Planned)
- Compile all findings into a master strategy document.
- Outline the step-by-step implementation roadmap for Keith.
