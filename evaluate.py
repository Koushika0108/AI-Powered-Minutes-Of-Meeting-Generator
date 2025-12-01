# evaluation.py
# This script evaluates the performance of your Meeting Minutes Generator

from sklearn.metrics import precision_score, recall_score, f1_score
from nltk.translate.bleu_score import sentence_bleu
from rouge_score import rouge_scorer

# Simulated ground truth action items (human annotated)
true_action_items = [
    "Send an email to all staff by Friday to clarify parking allocation",
    "Organize a morale boosting event",
    "Coordinate with electricity supplier to ensure backup systems are tested"
]

# Predicted action items from AI system
predicted_action_items = [
    "Send an email to all staff by flymator Clarify parking allocation",
    "Organizer morale boosting event",
    "Coordinate with electricity supplier and then sure backup systems are tested"
]

# Convert to sets of words for simple matching
true_sets = [set(item.lower().split()) for item in true_action_items]
pred_sets = [set(item.lower().split()) for item in predicted_action_items]

# Binary relevance: does each predicted item roughly match a true item?
matches = [int(any(pred & true for true in true_sets)) for pred in pred_sets]
true_labels = [1] * len(true_action_items)

# Evaluate binary classification
precision = precision_score(true_labels, matches)
recall = recall_score(true_labels, matches)
f1 = f1_score(true_labels, matches)

print("\n✅ Action Item Extraction Evaluation")
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))

# Simulated summaries
reference_summary = "There are only five parking spaces. Staff morale is low. A power outage occurred last Friday."
generated_summary = "Only five parking spaces are allocated. Morale is down. There was a power outage last Friday."

# Evaluate ROUGE
scorer = rouge_scorer.RougeScorer(['rouge1', 'rougeL'], use_stemmer=True)
rouge_scores = scorer.score(reference_summary, generated_summary)

print("\n📝 Summary Evaluation - ROUGE")
for metric, score in rouge_scores.items():
    print(f"{metric}: Precision={score.precision:.2f}, Recall={score.recall:.2f}, F1={score.fmeasure:.2f}")

# Evaluate BLEU
bleu_score = sentence_bleu([reference_summary.split()], generated_summary.split())
print("\n🧠 Summary Evaluation - BLEU")
print(f"BLEU Score: {bleu_score:.2f}")