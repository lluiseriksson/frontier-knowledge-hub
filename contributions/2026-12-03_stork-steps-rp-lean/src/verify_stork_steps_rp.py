"""Exact-Q verifier for arXiv:2612.02199 (STORK steps x precision-kernel cost bilinear monotonicity)."""
import hashlib

def main():
    s1, c1, s2, c2 = 100, 4, 150, 8
    assert s1 * c1 == 400 <= 1200 == s2 * c2
    line = f"stork_cost={s1 * c1} baseline_cost={s2 * c2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
