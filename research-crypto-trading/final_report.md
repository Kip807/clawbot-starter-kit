# Final Report: Crypto Trading Research for AI Agents

## 1. Executive Summary
Building an AI trading agent in 2026 requires a "layered" approach: combining technical indicators (price action) with real-time sentiment analysis (social signals) and strict automated risk management (kill switches). The most promising path for an independent developer is using open-source frameworks like **TensorTrade** combined with a robust exchange API.

## 2. Core Strategies for AI Agents
### A. Sentiment-Triggered Scalping
- **Concept:** Trade fast moves following news breaks or social media spikes.
- **Implementation:** Use APIs (e.g., Guavy, Messari) to monitor sentiment scores. If sentiment for $BTC spikes > 20% in 5 mins, enter a long position with a tight stop-loss.
- **Edge:** AI can process news faster than human traders.

### B. Reinforcement Learning (RL)
- **Concept:** Train an agent in a simulated environment to find its own "alpha."
- **Tools:** Use **TensorTrade** (Python). It allows you to build custom "environments" using Gym and train models using Keras/TensorFlow.
- **Edge:** Adapts to changing market regimes without hardcoded rules.

### C. Cross-Exchange Arbitrage (Low Risk)
- **Concept:** Profit from price differences of the same asset across different exchanges.
- **Implementation:** Use unified libraries like **CCXT** to monitor multiple exchanges (Binance, Kraken, Coinbase) simultaneously.
- **Edge:** Market neutral; doesn't depend on whether the price goes up or down.

## 3. Recommended Infrastructure
| Component | Recommendation | Why? |
|-----------|----------------|------|
| **Exchange Library** | **CCXT** (Python/JS) | Supports 100+ exchanges with a single unified API. |
| **Framework** | **TensorTrade** | Modular, open-source, and handles the "trading gym" boilerplate. |
| **Data Feed** | **CoinGecko API** | Best balance of free-tier data and historical depth. |
| **Hosting** | **Cloud VPS (IP Whitelisted)** | Essential for low latency and security (fixed IP for API access). |

## 4. Safety & Risk Roadmap (The "Defense first" approach)
1. **API Isolation:** Separate sub-accounts with limited funds. `Withdraw` permission **MUST** be OFF.
2. **Hard Kill-Switch:** A script that monitors the account and cancels all orders if equity drops 5%.
3. **The 2-Week Rule:** No real capital for the first 14 days. Run in "Paper Trading" mode to verify that slippage doesn't eat the profit.

## 5. Implementation Steps for Keith
1. **Step 1:** Set up a dedicated Binance/Kraken sub-account with $100.
2. **Step 2:** Install `tensortrade` and `ccxt` in a fresh Python environment.
3. **Step 3:** Implement a simple "Trend Following" bot first to test the connection.
4. **Step 4:** Layer in Sentiment Analysis via a free-tier News API.
5. **Step 5:** Gradual scaling once the bot survives 100 trades with a positive win rate.
