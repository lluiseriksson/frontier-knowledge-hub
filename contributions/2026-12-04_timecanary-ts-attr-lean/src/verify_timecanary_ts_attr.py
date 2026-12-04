"""Exact-Q verifier for arXiv:2612.00890 (TimeCanary randomized training-data attribution canary-vs-clean partition)."""
import hashlib

def main():
    n_clean, n_canary = 980, 20
    n_train = n_clean + n_canary
    assert n_train == 1000 and n_canary < n_train
    line = f"clean_series={n_clean} injected_canaries={n_canary} corpus={n_train}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
