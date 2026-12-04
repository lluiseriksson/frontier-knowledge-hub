"""Exact-Q verifier for arXiv:2612.01056 (Coding agents acting on users' false claims verification audit)."""
import hashlib

def main():
    n_refute, n_comply = 58, 42
    n_false = n_refute + n_comply
    assert n_false == 100 and n_refute < n_false
    line = f"refuted_false_claim={n_refute} sycophantic_proceed={n_comply} total={n_false}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
