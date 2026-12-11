# AI Red Teamer – Notes

## Applications of AI in InfoSec

### Initializing conda

```bash
eval "$(/home/$USER/miniconda3/bin/conda shell.$(ps -p $$ -o comm=) hook)"
conda init

conda create -n ai python=3.11
conda activate ai
conda deactivate
jupyter lab
```

### Evaluating AI models

Using spam detection as the example:

| Metric | Question it answers | Formula |
|---|---|---|
| **Accuracy** | How often is the model correct? | (TP + TN) / All |
| **Precision** | When it says "spam", how often is it correct? | TP / (TP + FP) |
| **Recall** | How much of all the spam was detected? | TP / (TP + FN) |
| **F1** | Are precision and recall both high? | 2·P·R / (P + R) |

Four example models on the same 1000 emails (100 spam, 900 legitimate):

| Model | TP | FP  | FN  | TN  | Accuracy | Precision  | Recall | F1  |
|-------|---:|----:|----:|----:|---------:|-----------:|-------:|----:|
| A     |  0 |   0 | 100 | 900 |      90% | N/A (0/0)* |     0% |  0% |
| B     | 20 |   0 |  80 | 900 |      92% |       100% |    20% | 33% |
| C     | 98 | 202 |   2 | 698 |    79.6% |        33% |    98% | 49% |
| D     | 90 |  10 |  10 | 890 |      98% |        90% |    90% | 90% |

\* Libraries usually report 0 in this case.

- **A** has 90% accuracy and is completely useless.
- **B** is never wrong when it raises an alert, but it lets 80% of spam through.
- **C** catches almost everything, but 2 out of 3 emails in the spam folder are legitimate. Its accuracy is lower than A's, even though A does nothing.
- **F1** is not a simple average. For B, a simple average would give 60%, while F1 gives 33%, because it heavily penalizes the weaker of the two values.

### In SOC terms

- **Low precision** means alert fatigue: analysts are drowning in false positives.
- **Low recall** means a detection gap: an attack gets through without triggering an alert.
- A **type B** rule is quiet and reliable, but misses a lot. A **type C** rule is a broad hunting query.

### Beyond the numbers

When evaluating a model's metrics (accuracy: 0.9750, precision: 0.9300, recall: 0.9100, F1-score: 0.9200), consider the following:

1. Are these metrics consistent across different segments of the data?
2. Does the dataset represent real-world conditions, including the presence of class imbalances?
3. Are external factors, such as the cost of false positives or false negatives, properly accounted for?

## Introduction to Red Teaming AI

### OWASP Top 10 for LLM

1. **Prompt Injection** – manipulate the LLM's input directly or indirectly to cause malicious or illegal behaviour
2. **Sensitive Information Disclosure** – trick the LLM into revealing sensitive information in its response
3. **Supply Chain** – exploit vulnerabilities in any part of the LLM supply chain
4. **Data and Model Poisoning** – inject malicious or misleading data into the LLM's training data, degrading performance or creating backdoors
5. **Improper Output Handling** – the LLM's output is handled insecurely, resulting in injection vulnerabilities such as XSS, SQLi or command injection
6. **Excessive Agency** – exploit insufficiently restricted LLM access (e.g. tools or permissions the LLM shouldn't have)
7. **System Prompt Leakage** – trick the LLM into revealing its system instructions, potentially enabling more advanced attack vectors
8. **Vector and Embedding Weaknesses** – exploit vulnerabilities in how vectors and embeddings are handled or stored in Retrieval-Augmented Generation (RAG) applications
9. **Misinformation** – LLM-generated responses contain false information, potentially resulting in security issues
10. **Unbounded Consumption** – attackers feed the LLM inputs that cause high resource consumption, potentially disrupting the service or generating high costs

### Google's Secure AI Framework (SAIF)

SAIF provides actionable principles for securely developing the entire AI pipeline. It is divided into four areas:

- **Data** – all components related to data, such as data sources, data filtering and processing, and training data
- **Infrastructure** – the hardware, data storage and development platforms. It covers the model frameworks and code required to run the AI application, the training, tuning and evaluation processes, data and model storage, and deploying the model (model serving)
- **Model** – the central area of any AI application. It covers the model itself, input handling and output handling
- **Application** – the interaction with the AI application

#### SAIF Risks

1. **Data Poisoning** – inject malicious or misleading data into the model's training data
2. **Unauthorized Training Data** – the model is trained on data it isn't authorized to use
3. **Model Source Tampering** – manipulate the model's source code or weights
4. **Excessive Data Handling** – data collection or retention goes beyond what the privacy policy allows
5. **Model Exfiltration** – attackers gain unauthorized access to the model itself, stealing intellectual property
6. **Model Deployment Tampering** – manipulate the components used to deploy the model
7. **Denial of ML Service** – feed the model inputs that cause high resource consumption
8. **Model Reverse Engineering** – reconstruct the model by analyzing its inputs and outputs, stealing intellectual property
9. **Insecure Integrated Component** – exploit vulnerabilities in software that interacts with the model
10. **Prompt Injection** – manipulate the model's input directly or indirectly
11. **Model Evasion** – apply slight perturbations to the model's input to cause incorrect predictions
12. **Sensitive Data Disclosure** – trick the model into revealing sensitive information in its response
13. **Inferred Sensitive Data** – the model reveals sensitive information by inferring it from training data or prompts. Unlike Sensitive Data Disclosure, the model never had direct access to that data
14. **Insecure Model Output** – the output is handled insecurely, potentially resulting in injection vulnerabilities
15. **Rogue Actions** – attackers exploit insufficiently restricted model access to cause harm

#### SAIF Controls

- Input Validation and Sanitization
- Output Validation and Sanitization
- Adversarial Training and Testing
