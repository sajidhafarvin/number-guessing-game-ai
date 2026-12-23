# Number Guessing Game AI 🧠

> **My 2nd self-learning project**, built to practise AI/ML and Streamlit.

Think of a number from 1 to 100, and a reinforcement learning agent will try to find it using your "Higher / Lower" answers.

## Features
- Two-page Streamlit app: start screen and game screen
- Agent trained with Monte Carlo value learning (3,000 simulated games)
- Range bar showing where the number can still be

## How it works
- **State:** how many numbers are still possible
- **Action:** where to guess inside the range (10% to 50% from the bottom)
- **Goal:** fewer guesses per game

## Results (average guesses, simulation)
| Strategy | Average guesses |
|---|---|
| Random guess inside range | ~7.5 |
| RL agent | ~5.8 |
| Binary search | ~5.8 |

Binary search is already optimal here and never needs more than 7 guesses. The middle position is one of the agent's choices, so this is a small learning exercise, and the agent can sometimes need more than 7.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Tech
Python, Streamlit, reinforcement learning
