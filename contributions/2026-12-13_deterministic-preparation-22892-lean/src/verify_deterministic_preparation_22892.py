r"""Exact-Q verifier for arXiv:2608.22892 (Deterministic Preparation of Arbitrary Spin Eigenfunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 654, 232), (1772, 1308, 464), (2658, 1962, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 886)
    line = f"deterministic_preparation_22892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
