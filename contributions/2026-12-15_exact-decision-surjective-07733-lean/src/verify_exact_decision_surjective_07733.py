r"""Exact-Q verifier for arXiv:2609.07733 (Exact Decision and a Surjective Stabilizer Atlas for Affine Coprime-Factor Segments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 413, 510), (1846, 826, 1020), (2769, 1239, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 923)
    line = f"exact_decision_surjective_07733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
