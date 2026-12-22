# Machine Learning Basics
## How to go through it
Follow M1 to M7 in order. M8 is a light extra, so take a quick look or save it for later.
For each topic: read or watch, do the "Try it", then answer the matching question file.

Use **Google's ML Crash Course** as your main path, and **StatQuest** whenever something doesn't click.
You don't need to finish every resource listed.

## M1: What is Machine Learning?
Sometimes we write the rules ourselves. Sometimes we show examples and let the computer work them out.
- **Learn:** AI vs ML vs deep learning; dataset, sample, feature, label, model, prediction; training vs inference; when a simple rule is better
- **Read / watch:** Google's Introduction to ML, Crash Course overview, freeCodeCamp's *Machine Learning for Everybody*, Google's *Machine Learning Foundations* Episode 1
- **Links:** [Intro to ML](https://developers.google.com/machine-learning/intro-to-ml) · [Crash Course](https://developers.google.com/machine-learning/crash-course) · [ML for Everybody](https://www.youtube.com/watch?v=i_LwzRVP7bg) · [Foundations Ep. 1 (search)](https://www.youtube.com/results?search_query=google+machine+learning+foundations+episode+1)
- **Try it:** Think of one task for rules, one for supervised learning, and one where an agent has to learn by trying.

## M2: Types of Machine Learning
The big difference is what kind of feedback the model gets.
- **Learn:** supervised (has answers), unsupervised (finds structure on its own), reinforcement (acts and gets rewards); regression vs classification
- **Read / watch:** Crash Course on supervised learning and classification, StatQuest's ML videos
- **Links:** [Intro to ML](https://developers.google.com/machine-learning/intro-to-ml) · [Classification](https://developers.google.com/machine-learning/crash-course/classification) · [StatQuest video index](https://statquest.org/video-index/)
- **Try it:** Sort some tasks into regression, classification, clustering or RL.

## M3: Data and Features
A model is only as good as what you feed it. Messy data gives shaky results.
- **Learn:** rows and columns; numerical vs categorical; labels and feature selection; missing values and outliers; train/validation/test splits; data leakage
- **Read / watch:** Google's guides on numerical data, categorical data and overfitting; StatQuest on cross validation; data preprocessing tutorials
- **Links:** [Numerical data](https://developers.google.com/machine-learning/crash-course/numerical-data) · [Categorical data](https://developers.google.com/machine-learning/crash-course/categorical-data) · [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting) · [StatQuest cross validation](https://www.youtube.com/results?search_query=statquest+cross+validation) · [Preprocessing videos](https://www.youtube.com/results?search_query=data+preprocessing+python)
- **Try it:** Load a small CSV in pandas. Find the features, target and missing values, then split it.

## M4: Linear Regression
Your first real model: predicting a number.
- **Learn:** input, target, weight, bias; fitting a line; error and mean squared error; multiple features; underfitting
- **Read / watch:** Crash Course and StatQuest on linear regression
- **Links:** [Linear regression](https://developers.google.com/machine-learning/crash-course/linear-regression) · [StatQuest videos](https://www.youtube.com/results?search_query=statquest+linear+regression)
- **Try it:** Predict a value with scikit-learn and plot actual vs predicted.

## M5: Classification
Now we predict a category, like "brake" or "don't brake".
- **Learn:** binary and multiclass; logistic regression; probabilities and thresholds; confusion matrix; accuracy, precision, recall, F1
- **Read / watch:** Crash Course on logistic regression and classification; StatQuest on logistic regression and confusion matrices
- **Links:** [Logistic regression](https://developers.google.com/machine-learning/crash-course/logistic-regression) · [Classification](https://developers.google.com/machine-learning/crash-course/classification) · [StatQuest logistic regression](https://www.youtube.com/results?search_query=statquest+logistic+regression) · [StatQuest confusion matrix](https://www.youtube.com/results?search_query=statquest+confusion+matrix)
- **Try it:** Train a classifier, check its accuracy and look at its confusion matrix.

## M6: Loss and Learning
To improve, a model has to know how wrong it is.
- **Learn:** parameters; loss vs metric; MSE and cross-entropy; gradient descent and learning rate; epochs, batches, iterations
- **Read / watch:** Crash Course on loss and gradient descent; StatQuest and 3Blue1Brown on gradient descent
- **Links:** [Loss and gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression) · [StatQuest gradient descent](https://www.youtube.com/results?search_query=statquest+gradient+descent) · [3Blue1Brown gradient descent](https://www.youtube.com/results?search_query=3blue1brown+gradient+descent)
- **Try it:** Plot a loss curve. What is happening when it drops, flattens or jumps around?

## M7: Evaluation and Overfitting
Memorising isn't learning. What matters is how the model does on data it hasn't seen.
- **Learn:** train, validation and test scores; overfitting vs underfitting; bias and variance; cross-validation; fair baselines
- **Read / watch:** Crash Course on generalization; StatQuest on bias/variance and cross validation
- **Links:** [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting) · [Exercises](https://developers.google.com/machine-learning/crash-course/exercises) · [StatQuest bias and variance](https://www.youtube.com/results?search_query=statquest+bias+and+variance) · [StatQuest cross validation](https://www.youtube.com/results?search_query=statquest+cross+validation)
- **Try it:** Compare train and test scores. What could a big gap mean?

## M8: Clustering and Dimensionality Reduction (light touch)
Finding patterns when there are no labels.
- **Learn:** K-means and centroids; feature scaling; the idea behind PCA
- **Read / watch:** Google on clustering and dimensionality reduction; StatQuest on K-means and PCA
- **Links:** [Clustering](https://developers.google.com/machine-learning/clustering) · [PCA docs (scikit-learn)](https://scikit-learn.org/stable/modules/decomposition.html#pca) · [StatQuest K-means](https://www.youtube.com/results?search_query=statquest+k-means) · [StatQuest PCA](https://www.youtube.com/results?search_query=statquest+pca)
- **Try it:** Run K-means on two features and plot the groups.

## Want to go deeper?
- [Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) (DeepLearning.AI / Stanford)
- [NPTEL: Introduction to Machine Learning](https://onlinecourses.nptel.ac.in/noc24_cs51/preview) (IIT Madras), more mathematical

## What matters most for our project
Data and features, regression and classification, loss, gradient descent, and testing on unseen data.
Don't rush to code lots of algorithms. Next up are neural networks and PyTorch, then reinforcement learning.

Happy learning, and see you on the track!
