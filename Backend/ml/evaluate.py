from sklearn.metrics import classification_report, confusion_matrix, precision_score, recall_score


def evaluate_demo_model():
    y_true = [0, 0, 0, 1, 1, 1]
    y_pred = [0, 0, 1, 1, 1, 0]

    return {
        "precision": precision_score(y_true, y_pred),
        "recall": recall_score(y_true, y_pred),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
        "classification_report": classification_report(y_true, y_pred, output_dict=True),
    }


if __name__ == "__main__":
    print(evaluate_demo_model())

