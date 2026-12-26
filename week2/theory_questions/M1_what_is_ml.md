# M1: What is Machine Learning?

Name / roll number: Vivaan Singhania / 25B2136

**Q1** How do rule-based programming and machine learning differ? Give one driving example of each.

Answer:
1. The programmer is the person who is setting the rules in rule-based programming, whereas in machine learning we only decide the parameters and the values of the parameters are updated as the model learns from the given data.
2. if it was a rule-based programming algorithm, then when my car would be near a turn, I would write an if statement saying that if the road is at an angle ahead, then we have to click on the brakes. But if it was an ML based algorithm, then there would only exist the parameters of turning angle and brake, and the values would be adjusted by learning from the example data.
3. To make the car go at a high speed, I would want it to slow down at the turns, but not all turns are at the same angle, which would make it cumbersome to keep writing an if statement for the turning angle at every turn, whereas the parameters would get easily tuned in the ML approach.

**Q2** To predict steering from human replays, identify the sample, features, label, model and prediction.

Answer:
Sample: one frame of a replay
Features: the speed and the turning angle
Label: the steering applied by the human in that frame
Model: the mathematical formula that we use to manipulate the features to get the prediction
Prediction: the value of steering that the model gives as output

**Q3** Where do training and inference happen in a racing agent? Which has the tighter time limit, and why?

Answer:
Training: happens while we are designing the model and it learns the parameter values from the recorded data, before the race. There is no exact time limit since we are just trying to find the most optimal model
Inference: happens while the agent is actually driving, where it has to give an output again and again
Tighter time limit: inference, because if the calculation arrives late it has already missed the point of being there, and we are already on the next frame, whose calculation should have arrived by now. This will either ruin our speed or crash our car

**Q4** Pick one racing task better solved by rules and one better solved by ML. Justify both.

Answer:
Rules: following a known optimal raceline on a simple track. If the track follows a very simple pattern or already has an extremely optimized mathematical raceline, there is no use of ML, because a rule-based driver will already be hitting the most optimum speed
ML: overtaking other cars when multiple agents are racing with us. This adds randomness to the race, which is almost impossible to handle with rule-based programming. ML would do better if we have replays with a lot of other race cars in them
