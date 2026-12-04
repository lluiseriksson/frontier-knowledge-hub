"""Exact-Q verifier for arXiv:2612.00350 (Root-n UQPE estimator variance-quadrupling scaling identity (2s)^2 = 4s^2)."""
import hashlib

def main():
    s = 9
    assert (2 * s) ** 2 == 4 * (s ** 2) == 324
    line = f"root_n={s} double_root_n_sq={(2 * s) ** 2} four_n={4 * s * s}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
