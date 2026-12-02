# Data Analytics using Python

## Labs

| S.No | Lab | Description |
|---|---|---|
| 1 | [Churn Model Pipeline](labs/lab-01) | Predict which telecom customers will leave with a reproducible machine learning workflow. Build a leakage-safe preprocessing and model pipeline, tune tree ensembles with cross-validation, and report the final model. |
| 2 | [Forward and Backward Pass](labs/lab-02) | Train a small neural network by hand on a non-linear classification problem. Implement the forward pass and loss, compute and verify gradients, and watch activations and the decision boundary change during training. |
| 3 | [Digit Recognition MLP](labs/lab-03) | Recognise handwritten digits with a multilayer perceptron. Prepare image data, build and train the network in Keras, read learning curves, apply early stopping and study the digits it gets wrong. |
| 4 | [Loan Default MLP](labs/lab-04) | Estimate loan default risk from application data with neural networks. Compare optimisers, network width and depth, apply dropout and batch normalisation, and save and reload the best model. |
| 5 | [Transfer Learning on Scenes](labs/lab-05) | Classify natural scene photos when labelled data is limited. Compare a CNN trained from scratch with a frozen and a fine-tuned pretrained network on accuracy and training time. |
| 6 | [Store Sales Forecasting](labs/lab-06) | Forecast weekly retail sales across many stores with recurrent networks. Prepare windowed time series, compare simple baselines with LSTM models and add seasonal history as an input. |
| 7 | [GloVe Embedding Explorer](labs/lab-07) | Examine pretrained word embeddings before using them in a model. Measure similarity, find nearest neighbours, solve word analogies, and cluster and visualise words in two dimensions. |
| 8 | [NER on News Text](labs/lab-08) | Extract people, organisations and places from news stories with pretrained models. Compare a spaCy model with a transformer-based tagger and evaluate entity-level accuracy by entity type. |
| 9 | [Airline Complaint Pipeline](labs/lab-09) | Route airline complaints from social media to the right team. Clean and preprocess tweets, train and save a text classification pipeline, and produce labelled output with confidence flags. |
| 10 | [Zero-Shot Complaint Tagging](labs/lab-10) | Tag airline complaints without any labelled training data using pretrained transformers. Evaluate zero-shot classification and the effect of label wording, and compare masked and generative language models. |
| 11 | [Review Prompt Templates](labs/lab-11) | Summarise product reviews with a large language model. Count tokens and cost, and compare zero-shot, few-shot and structured-output prompt templates built with LangChain. |
| 12 | [Evaluating the UPI Chatbot](labs/lab-12) | Measure the answer quality of a retrieval-augmented UPI chatbot on a fixed test set. Compare chunking choices with RAGAS metrics and set up a regression check for future changes. |
| 13 | [UPI Chatbot App in Streamlit](labs/lab-13) | Turn the UPI FAQ chatbot into a web application. Build a Streamlit chat interface with cited sources, user feedback and live usage metrics. |

## Mini Projects

| S.No | Mini Project | Description |
|---|---|---|
| 1 | [Delivery Time Prediction](mini-projects/mini-project-01) | Predict food delivery times and flag late orders from Indian delivery data. Fit regression models, diagnose underfitting and overfitting, and compare common classifiers on a shared set of metrics. |
| 2 | [Retail Customer Segmentation](mini-projects/mini-project-02) | Segment online retail customers from a year of purchase history. Engineer RFM features, choose and validate K-Means clusters, visualise segments and flag unusual customers. |
| 3 | [Fashion Image Classifier](mini-projects/mini-project-03) | Classify clothing images with a convolutional neural network built from scratch. Add regularisation and data augmentation, test robustness to shifted images and analyse per-class accuracy. |
| 4 | [Food Review Sentiment](mini-projects/mini-project-04) | Classify food product reviews as positive or negative. Compare a sentiment lexicon, a TF-IDF classifier and an LSTM with pretrained embeddings, and analyse their errors. |
| 5 | [UPI FAQ Chatbot](mini-projects/mini-project-05) | Answer UPI questions from official NPCI FAQ pages with retrieval-augmented generation. Chunk and index the pages in a vector store, test retrieval and generate cited answers with an LLM through LangChain. |
