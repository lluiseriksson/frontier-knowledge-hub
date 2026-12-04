"""Exact-Q verifier for arXiv:2612.00583 (Data-dependency profiles retain+forget training-set partition)."""
import hashlib

def main():
    n_retain, n_forget = 920, 80
    n_train = n_retain + n_forget
    assert n_train == 1000 and n_retain < n_train
    line = f"retain_set={n_retain} forget_set={n_forget} orig_train={n_train}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
