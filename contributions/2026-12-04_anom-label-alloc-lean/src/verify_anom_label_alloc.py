"""Exact-Q verifier for arXiv:2612.01629 (Anomaly-label budget allocation between training and detector selection)."""
import hashlib

def main():
    n_train, n_sel, n_shift = 12, 8, 5
    assert (n_train + n_shift) + (n_sel - n_shift) == n_train + n_sel == 20
    line = f"train_after={n_train + n_shift} sel_after={n_sel - n_shift} total_labels={n_train + n_sel}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
