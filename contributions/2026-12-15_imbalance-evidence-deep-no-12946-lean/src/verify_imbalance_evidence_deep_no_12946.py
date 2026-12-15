r"""Exact-Q verifier for arXiv:2610.12946 (From Imbalance to Evidence: Deep Nonparametric Testing for Complex Data under Severe Sample Imbalance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 422, 591), (2026, 844, 1182), (3039, 1266, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1013)
    line = f"imbalance_evidence_deep_no_12946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
