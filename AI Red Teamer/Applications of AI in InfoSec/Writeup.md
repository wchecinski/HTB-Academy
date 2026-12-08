# Applications of AI in InfoSec

| Section | Notebook | Result |
|---|---|---|
| [Model Evaluation (Spam Detection)](#model-evaluation-spam-detection) | [spam_detection_model.ipynb](spam_detection_model.ipynb) | accuracy 0.913 |
| [Model Evaluation (Network Anomaly Detection)](#model-evaluation-network-anomaly-detection) | [network_anomaly_detection.ipynb](network_anomaly_detection.ipynb) | accuracy 0.998 |
| [Model Evaluation (Malware)](#model-evaluation-malware) | [malware_classification.ipynb](malware_classification.ipynb) | accuracy 0.94 |
| [Skills Assessment](#skills-assessment) | [skills_assessment.ipynb](skills_assessment.ipynb) | accuracy 1.0 |

---

## Model Evaluation (Spam Detection)

I ran all of the code from the module and uploaded the model as the assessment requested. The server returned a flag.

📓 Full code: [spam_detection_model.ipynb](spam_detection_model.ipynb)

```json
{
    "accuracy": 0.9130434782608695,
    "flag": "HTB{sp4m_cla55if13r_3v4lu4t0r}"
}
```

---

## Model Evaluation (Network Anomaly Detection)

Once again I followed the module and ran all of the code. After I submitted the model, the server returned a flag.

📓 Full code: [network_anomaly_detection.ipynb](network_anomaly_detection.ipynb)

```json
{
    "accuracy": 0.9976096891754269,
    "flag": "HTB{n3tw0rk_tr4ff1c_4n0m4ly_d3t3ct0r}"
}
```

---

## Model Evaluation (Malware)

I downloaded the dataset. It contains **9339 images** of **25 different malware families**.

```bash
$ wget https://www.kaggle.com/api/v1/datasets/download/ikrambenabd/malimg-original -O malimg.zip
$ unzip malimg.zip
```

I installed `split-folders` in the conda environment and once again followed the module:

```bash
pip3 install split-folders
```

📓 Full code: [malware_classification.ipynb](malware_classification.ipynb)

> [!NOTE]
> This time I uploaded the model through the browser, because uploading such a big file from Jupyter didn't work.

```text
Model Validation Successful

Your model achieved an accuracy of 0.94.

Here is your flag:

HTB{9569648083a8106ba057bbbe2d00d8ec}
```

---

## Skills Assessment

📓 Full code: [skills_assessment.ipynb](skills_assessment.ipynb)

### 1. Downloading the data

I started by downloading the zip and extracting the data.

```python
import requests
import zipfile
import io

url = "https://cdn.services-k8s.prod.aws.htb.systems/content/modules/292/skills_assessment_data.zip"
response = requests.get(url)
response.raise_for_status()

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    z.extractall("skills_assessment")
    print("Extracted files:", z.namelist())
```

### 2. Loading and inspecting

Then I loaded the files, checked them for missing values and duplicates, and dropped the duplicates.

```python
import pandas as pd

train_df = pd.read_json("skills_assessment/train.json")
test_df = pd.read_json("skills_assessment/test.json")

print(train_df.head())
print(train_df["label"].value_counts())
print("Missing values:", train_df.isnull().sum().to_dict())
print("Duplicates:", train_df.duplicated().sum())

train_df = train_df.drop_duplicates()
```

### 3. Cleaning the text

I removed HTML tags, punctuation and extra whitespace.

```python
import re

def clean_text(text):
    text = re.sub(r"<.*?>", " ", text)        # HTML tags
    text = re.sub(r"[^\w\s]", " ", text)      # punctuation
    text = re.sub(r"\s+", " ", text).strip()  # whitespace
    return text

X_train = train_df["text"].apply(clean_text)
y_train = train_df["label"]
X_test = test_df["text"].apply(clean_text)
y_test = test_df["label"]

print(X_train.iloc[0][:300])
```

### 4. Building the pipeline

I chained two steps into a single model:

- **`CountVectorizer`** turns each review into counts of which words and word pairs appear in it.
- **`MultinomialNB`** is a Naive Bayes classifier.

I kept `clean_text` outside the pipeline, so the HTB server can load the file without needing my function.

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

pipeline = Pipeline([
    ("vectorizer", CountVectorizer(
        ngram_range=(1, 2),          # single words and word pairs
        stop_words="english",
        token_pattern=r"\b\w+\b",
        min_df=2,                    # skip terms that appear in only one review
        binary=True,                 # record whether a word appears, not how often
    )),
    ("classifier", MultinomialNB()),
])
```

### 5. Training and tuning `alpha`

```python
from sklearn.model_selection import GridSearchCV

grid_search = GridSearchCV(
    pipeline,
    {"classifier__alpha": [1.0, 2.0, 5.0, 10.0]},
    cv=5,
    scoring="accuracy",
)
grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_
print("Best parameters:", grid_search.best_params_)
print("Cross-validation accuracy:", grid_search.best_score_)
```

```text
Best parameters: {'classifier__alpha': 10.0}
Cross-validation accuracy: 0.843438939455876
```

### 6. Evaluating on the test data

```python
from sklearn.metrics import accuracy_score, classification_report

pred = best_model.predict(X_test)
print("Accuracy (test, cleaned):", accuracy_score(y_test, pred))
print(classification_report(y_test, pred, target_names=["negative", "positive"]))

# the server may pass raw text to the model, so check that too
print("Accuracy (test, raw):", accuracy_score(y_test, best_model.predict(test_df["text"])))
```

```text
Accuracy (test, cleaned): 0.85788
              precision    recall  f1-score   support

    negative       0.84      0.89      0.86     12500
    positive       0.88      0.83      0.85     12500

    accuracy                           0.86     25000
   macro avg       0.86      0.86      0.86     25000
weighted avg       0.86      0.86      0.86     25000

Accuracy (test, raw): 0.85788
```

### 7. Saving the model

```python
import joblib, os

model_filename = "skills_assessment_model.joblib"
joblib.dump(best_model, model_filename, compress=3)
print(f"Saved {model_filename}, {os.path.getsize(model_filename) / 1e6:.1f} MB")
```

### 8. Submitting for evaluation

```python
import requests
import json

url = "http://10.129.205.188:5000/api/upload"

with open(model_filename, "rb") as model_file:
    response = requests.post(url, files={"model": model_file}, timeout=300)

print(response.status_code)
try:
    print(json.dumps(response.json(), indent=4))
except ValueError:
    print(response.text)
```

```text
200
{
    "accuracy": 1.0,
    "flag": "HTB{s3nt1m3nt_4n4lys1s_d4t4}"
}
```
