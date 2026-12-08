# AI Red Teamer – Notes

## Applications of AI in InfoSec

### Initializing conda

```bash
eval "$(/home/$USER/miniconda3/bin/conda shell.$(ps -p $$ -o comm=) hook)"
conda init

conda create -n ai python=3.11
conda activate ai
conda deactivate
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
