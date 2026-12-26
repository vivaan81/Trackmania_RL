# M2: Types of Machine Learning

Name / roll number: Vivaan Singhania / 25B2136

**Q1** What feedback does each get: supervised, unsupervised and reinforcement learning?

Answer:
Supervised: it gets to know if its answer was wrong or how far away it was from the correct answer, because the correct answer is already given to it
Unsupervised: there is no such feedback, the whole point is being able to find a pattern in the given data
Reinforcement: it usually gets a reward from a reward function, which says how good it did but not what the correct action would have been

**Q2** Classify: predict lap time; detect crash yes/no; group similar track sections; learn to drive from rewards.

Answer:
Predict lap time: supervised learning (regression), because past laps have their actual times and the answer is a number
Detect crash yes/no: supervised learning (classification), because the answer is either yes or no
Group similar track sections: unsupervised learning
Learn to drive from rewards: reinforcement learning

**Q3** Turn 'predict speed' into a classification task. What is gained and lost?

Answer:
Gained: the model can keep separate choices separate instead of averaging them. If the same corner is sometimes taken slow and sometimes fast, regression may predict a speed in between, whereas classification can show both as options
Lost: we are losing accuracy, because the actual predicted speed could have been some decimal value, but as a classification task we reduce it to something like low speed and high speed

**Q4** Why might copying human driving fail where reinforcement learning could succeed? Also give one drawback of RL.

Answer:
Why copying can fail: not all replays will be perfect. In a lot of them the driver could just be bad or could have crashed, and the model will copy those mistakes. In reinforcement learning, the reward function lets the car keep getting better and better, to the point where it rarely crashes and goes at a really good speed
Drawback of RL: the early attempts will mostly crash, wasting training time
