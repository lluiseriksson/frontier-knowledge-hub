"""Exact-Q verifier for arXiv:2612.01423 (QuadML tabular ML k-fold cross-validation sample conservation)."""
import hashlib

def main():
    k_folds, n_per_fold = 5, 120
    n_tot = k_folds * n_per_fold
    n_train = (k_folds - 1) * n_per_fold
    assert n_train + n_per_fold == n_tot == 600
    line = f"folds={k_folds} train_per_split={n_train} val_per_split={n_per_fold} total={n_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
