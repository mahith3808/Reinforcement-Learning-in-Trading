# 🧠 Week 2 — Teaching Machines to Learn

### From Slot Machines to Smart Decisions 🎰

Last week you got comfortable with Python, NumPy, Pandas and Matplotlib. This week we meet the idea at the heart of the whole workshop: **Reinforcement Learning**.

Instead of telling a machine what to do, we let it try things, see what happens, and learn from the rewards it receives. We start with the simplest version of this problem, the **Multi-Armed Bandit**.

## 🎯 Goals for the Week

By the end of this week, you should be able to:

- Explain what an **agent**, **environment**, **action** and **reward** are.
- Describe the **exploration vs exploitation** trade-off in your own words.
- Understand the **Multi-Armed Bandit** problem.
- Implement the **greedy** and **ε-greedy** algorithms from scratch.
- Compare the two algorithms and explain why one performs better than the other.

## 🗺️ The Plan

### Step 1 — Watch the Introduction 🎥

Start with a short introduction to Reinforcement Learning:

📺 **[Introduction to Reinforcement Learning (YouTube)](https://www.youtube.com/watch?v=sGuiWX07sKw&list=PLzuuYNsE1EZAXYR4FJ75jcJseBmo4KQ9-&index=9)**

### Step 2 — Read Sutton & Barto 📖

Read **Chapters 1 and 2** of *Reinforcement Learning: An Introduction* by Sutton and Barto.

| Chapter | Topic |
| ------- | ----- |
| Chapter 1 | Introduction to Reinforcement Learning |
| Chapter 2 | Multi-Armed Bandits |

📘 **[Sutton & Barto, 2nd Edition (PDF)](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf)**

### Step 3 — Implement the Algorithms 💻

Open `work_on_bandits.ipynb` and implement:

- **Greedy** algorithm: always pick the action that currently looks best.
- **ε-greedy** algorithm: pick the best-looking action most of the time, but explore a random action with probability ε.

### Step 4 — Experiment and Compare 🔬

Run both algorithms and observe how they behave.

- Which algorithm earns more reward over time?
- Which one finds the best arm more often?
- What happens when you change the value of ε?

Then make the required changes to your code based on what you observe.

## ✅ What to Submit

- Your completed `work_on_bandits.ipynb`, with all cells run so the outputs and plots are visible.

Do your work inside the `week2/` folder.

First, bring this week's content into your fork:

```
git pull upstream main
```

When you are done, save your work to your fork:

```
git add .
git commit -m "Week 2 assignment"
git push origin main
```

## 💡 Tips

- Read the chapters before touching the code. The notebook will make much more sense.
- Run your experiments many times and average the results. A single run can be misleading because bandits are random.
- Plot your results. A graph of average reward over time shows the difference between the algorithms instantly.
- Stuck? Message in the group or DM your mentor. We're happy to help :)


**Good Luck! 🚀**
