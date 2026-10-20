from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

def evaluate_classical(Xtr, ytr, Xte, yte):
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000),
        'RBF SVM': SVC(kernel='rbf'),
        'Random Forest': RandomForestClassifier(n_estimators=180, random_state=42),
    }
    out = []
    fitted = {}
    for name, model in models.items():
        model.fit(Xtr, ytr)
        pred = model.predict(Xte)
        out.append({
            'model':name, 'accuracy':accuracy_score(yte,pred), 'f1':f1_score(yte,pred),
            'precision':precision_score(yte,pred), 'recall':recall_score(yte,pred)
        })
        fitted[name] = model
    return out, fitted
