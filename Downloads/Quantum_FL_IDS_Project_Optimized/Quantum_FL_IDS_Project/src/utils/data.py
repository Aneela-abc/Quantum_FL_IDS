from __future__ import annotations
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NSL_COLUMNS = [
    'duration','protocol_type','service','flag','src_bytes','dst_bytes','land','wrong_fragment','urgent',
    'hot','num_failed_logins','logged_in','num_compromised','root_shell','su_attempted','num_root',
    'num_file_creations','num_shells','num_access_files','num_outbound_cmds','is_host_login','is_guest_login',
    'count','srv_count','serror_rate','srv_serror_rate','rerror_rate','srv_rerror_rate','same_srv_rate',
    'diff_srv_rate','srv_diff_host_rate','dst_host_count','dst_host_srv_count','dst_host_same_srv_rate',
    'dst_host_diff_srv_rate','dst_host_same_src_port_rate','dst_host_srv_diff_host_rate','dst_host_serror_rate',
    'dst_host_srv_serror_rate','dst_host_rerror_rate','dst_host_srv_rerror_rate','label','difficulty'
]

def load_nsl_kdd(path: str | Path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"NSL-KDD file not found: {path}")
    df = pd.read_csv(path, header=None)
    cols = NSL_COLUMNS[:df.shape[1]]
    df.columns = cols
    label_col = 'label' if 'label' in df.columns else df.columns[-1]
    y = (df[label_col].astype(str).str.replace('.', '', regex=False).str.lower() != 'normal').astype(int).to_numpy()
    X = df.drop(columns=[c for c in ['label','difficulty'] if c in df.columns])
    return X, y

def make_demo_ids(n_samples=3200, seed=42):
    """Synthetic IDS-like fallback for local code verification only; not a replacement for NSL-KDD results."""
    rng = np.random.default_rng(seed)
    protocol = rng.choice(['tcp','udp','icmp'], n_samples, p=[0.65,0.25,0.10])
    service = rng.choice(['http','smtp','ftp','dns','ssh'], n_samples)
    flag = rng.choice(['SF','S0','REJ'], n_samples, p=[0.70,0.20,0.10])
    duration = rng.exponential(2.0, n_samples)
    src_bytes = rng.lognormal(6, 1.0, n_samples)
    dst_bytes = rng.lognormal(5.7, 1.1, n_samples)
    failed = rng.poisson(0.4, n_samples)
    serror = rng.beta(1.2, 5.0, n_samples)
    count = rng.poisson(20, n_samples)
    score = 0.8*(protocol=='icmp') + 0.7*(flag=='S0') + 0.4*failed + 1.4*serror + 0.00008*src_bytes + rng.normal(0,0.45,n_samples)
    y = (score > np.quantile(score, 0.54)).astype(int)
    X = pd.DataFrame({
        'duration':duration,'protocol_type':protocol,'service':service,'flag':flag,
        'src_bytes':src_bytes,'dst_bytes':dst_bytes,'num_failed_logins':failed,
        'serror_rate':serror,'count':count
    })
    return X, y

def preprocess(X, y, n_components=4, seed=42):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.22, stratify=y, random_state=seed)
    cat = X_train.select_dtypes(include=['object','category']).columns.tolist()
    num = [c for c in X_train.columns if c not in cat]
    prep = ColumnTransformer([
        ('num', StandardScaler(), num),
        ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat),
    ])
    Ztr = prep.fit_transform(X_train)
    Zte = prep.transform(X_test)
    # standardize expanded matrix before PCA
    scaler = StandardScaler()
    Ztr = scaler.fit_transform(Ztr)
    Zte = scaler.transform(Zte)
    pca = PCA(n_components=n_components, random_state=seed)
    Atr = pca.fit_transform(Ztr)
    Ate = pca.transform(Zte)
    # Angle squashing exactly matching project design
    Atr = np.pi * np.tanh(Atr / 2.0)
    Ate = np.pi * np.tanh(Ate / 2.0)
    return Atr.astype(np.float64), Ate.astype(np.float64), y_train.astype(int), y_test.astype(int), prep, scaler, pca

def horizontal_partition(X, y, n_clients=5, seed=42):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(X))
    parts = np.array_split(idx, n_clients)
    return [(X[p], y[p]) for p in parts]
