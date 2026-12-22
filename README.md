# 📈 RL in Trading
### Teaching Machines to Beat the Market 🤖

Ever wondered if you could teach a computer to trade stocks?

Instead of hardcoding trading strategies, what if we let an agent learn from its mistakes, experiment with different decisions, and gradually figure out when to **Buy, Sell, or Hold**?

Welcome to **RL in Trading** — a hands-on exploration of the intersection of Reinforcement Learning, Mathematics, Programming, and Finance.

Over this workshop, we'll go from Python fundamentals and the basics of Reinforcement Learning to building our very own trading agent using **Tabular Q-Learning**.

## 🎯 The End Goal

We'll eventually build an autonomous trading agent that learns to make trading decisions using historical stock market data.

Our agent will:
- Observe market conditions through features derived from historical price data.
- Choose between three actions: **Buy, Sell, or Hold**.
- Receive rewards based on its trading decisions.
- Learn through trial and error using Q-Learning.
- Be evaluated on unseen market data and compared against a simple Buy-and-Hold strategy.

Will our agent outperform simply buying a stock and holding onto it? Let's find out!

## 🗺️ The Roadmap

The workshop is divided into four modules, each building upon the previous one.

### Week 1 — Getting Our Hands Dirty with Python 🐍

Getting comfortable with the tools we'll use throughout the workshop.

- Python fundamentals
- NumPy for numerical computing
- Pandas for data manipulation
- Matplotlib for data visualisation

📂 **[Explore Week 1](./week1/)**

### Week 2 — Teaching Machines to Learn 🧠

An introduction to Reinforcement Learning and sequential decision-making.

- RL fundamentals: agents, environments, states, actions and rewards
- Exploration vs exploitation
- Multi-Armed Bandit Problem
- ε-greedy and Upper Confidence Bound (UCB)
- Implementing and experimenting with bandit algorithms

📂 **[Explore Week 2](./week2/)**

### Week 3 — From Slot Machines to Stock Markets 💹

Bridging the gap between theoretical RL and financial applications.

- Introduction to financial markets and historical price data
- Working with `yfinance`
- Returns, volatility and technical indicators
- Markov Decision Processes
- Formulating trading problems as RL environments

📂 **[Explore Week 3](./week3/)**

### Week 4 — Building Our Very Own Trading Agent 🚀

Putting everything together to build and evaluate a trading agent.

- Creating a custom trading environment
- Implementing Tabular Q-Learning
- Training an agent with Buy, Sell and Hold actions
- Backtesting on historical data
- Evaluating on unseen data
- Comparing against a Buy-and-Hold baseline

📂 **[Explore Week 4](./week4/)**

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical computations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |
| yfinance | Historical stock market data |
| Jupyter Notebook | Interactive experimentation |

## 🚀 Getting Started

Complete this setup before Week 1. Each step has instructions for Windows, macOS, and Linux.

### 1. Install Git
 
**Windows:** Download the installer from https://git-scm.com/download/win and accept the default options. Use **Git Bash** or **PowerShell** for the commands below.
 
**macOS:**
 
```bash
xcode-select --install
```
 
Or with Homebrew: `brew install git`
 
**Linux (Debian/Ubuntu):**
 
```bash
sudo apt update && sudo apt install git
```
 
On Fedora, use `sudo dnf install git`.
 
Check the install and set your identity:
 
```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```
 
You also need a free GitHub account: https://github.com/signup.
 
### 2. Install Python
 
Python 3.10 or newer is required.
 
**Windows:** Download the installer from https://www.python.org/downloads/. On the first screen, tick **Add python.exe to PATH**, then click **Install Now**.
 
**macOS:** Download the installer from https://www.python.org/downloads/macos/, or run `brew install python`.
 
**Linux (Debian/Ubuntu):**
 
```bash
sudo apt update && sudo apt install python3 python3-pip python3-venv
```
 
On Fedora, use `sudo dnf install python3 python3-pip`.
 
Check the install:
 
```bash
python --version
```
 
On macOS and Linux the command may be `python3`. If so, use `python3` and `pip3` wherever `python` and `pip` appear below.
 
### 3. Get the course materials
 
Fork this repository with the **Fork** button at the top right of the page, then clone your fork:
 
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```
 
Add the original repository as `upstream` so you can receive each week's new content:
 
```bash
git remote add upstream https://github.com/arushisboolied/Reinforcement-Learning-in-Trading.git
```
 
If you prefer not to use Git, click **Code → Download ZIP** and extract it. You will need to download the ZIP again each week (this is a hassle isnt it).
 
### 4. Create a virtual environment
 
A virtual environment keeps this workshop's packages separate from the rest of your system. Run these from the repository folder.
 
**Windows (PowerShell):**
 
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```
 
If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and try again.
 
**Windows (Command Prompt):**
 
```bat
python -m venv venv
venv\Scripts\activate.bat
```
 
**macOS and Linux:**
 
```bash
python3 -m venv venv
source venv/bin/activate
```
 
Your prompt starts with `(venv)` when the environment is active. Activate it again each time you open a new terminal.
 
### 5. Install the libraries
 
With the environment active:
 
```bash
pip install --upgrade pip
pip install -r requirements.txt
```
 
This installs NumPy, pandas, Matplotlib, yfinance, and Jupyter. To install them manually:
 
```bash
pip install numpy pandas matplotlib yfinance jupyter
```
 
### 6. Start Jupyter
 
From the repository folder, with the environment active:
 
```bash
jupyter notebook
```
 
A browser tab opens with your files. Open any `.ipynb` file to begin. Stop the server with `Ctrl + C` in the terminal.
 
### 7. Verify your setup
 
Run this in a new notebook cell:
 
```python
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
 
print("Python:", sys.version.split()[0])
print("NumPy:", np.__version__)
print("pandas:", pd.__version__)
 
data = yf.download("AAPL", period="1mo", progress=False)
data["Close"].plot(title="AAPL, last month")
plt.show()
```
 
If the versions print and a price chart appears, you are ready. The download needs an internet connection.
 
### 8. Get new weekly content
 
Each week's folder is added to the original repository. Bring it into your fork with:
 
```bash
git pull upstream main
```
 
Save your own work to your fork with:
 
```bash
git add .
git commit -m "Week 1 assignment"
git push origin main
```
 
Do your work inside the folder for the current week, for example `week1/`.
 
### Troubleshooting
 
**`python` is not recognized (Windows).** Python was not added to PATH. Rerun the installer, choose **Modify**, and enable the PATH option. Then open a new terminal.
 
**`pip` is not recognized.** Use `python -m pip install ...` instead.
 
**`python` does nothing or runs Python 2 (macOS, Linux).** Use `python3` and `pip3`.
 
**`jupyter` is not recognized, or a notebook cannot import a package.** The virtual environment is not active. Close Jupyter, activate the environment (step 4), and start Jupyter again.
 
**yfinance returns an empty table or an error.** Check your internet connection, then upgrade it with `pip install --upgrade yfinance`. Data requests are sometimes rate limited, so wait a minute and retry.
 
**`git pull upstream main` reports a conflict.** You edited a file that was also changed upstream. Copy your version somewhere safe, run `git checkout -- <file>` to reset it, and pull again.
 
If you are still stuck, dm us or message in the group about the issue :)
 

## 📊 The Final Showdown

At the end of the workshop, we'll put our agent to the test against a Buy-and-Hold strategy.

We'll explore metrics such as:

- **Cumulative Returns:** How much did our portfolio grow?
- **Sharpe Ratio:** How good were the returns relative to the risk taken?
- **Maximum Drawdown:** How bad was the worst peak-to-trough decline?
- **Transaction Costs:** How much do trading fees eat into our profits?

The goal isn't just to build an agent that makes money in a simulation, but to understand how well it learns, where it succeeds, and where it fails.

## 📚 Learning Resources

- [Reinforcement Learning: An Introduction — Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html)
- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [yfinance Documentation](https://ranaroussi.github.io/yfinance/)

## ⚠️ Disclaimer

This is an educational project intended to explore Reinforcement Learning and its applications in financial markets. Historical performance does not guarantee future results, and the trading agent is not intended for real-money trading.

After all, beating the market is a lot harder than beating a classroom example!

---

**Happy Learning, Happy Trading! 📈🤖**
