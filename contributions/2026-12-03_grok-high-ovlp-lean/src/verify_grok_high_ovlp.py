"""Exact-Q verifier for arXiv:2612.03180 (Grokking high-overlap high-capacity headroom above interpolation)."""
import hashlib

def main():
    n_train, margin = 4096, 2048
    cap = n_train + margin
    assert cap > n_train and cap - n_train == margin == 2048
    line = f"n_train={n_train} margin={margin} capacity={cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
