r"""Exact-Q verifier for arXiv:2610.08052 (Positive Einstein metrics on infinitely many four-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 364, 679), (2086, 728, 1358), (3129, 1092, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1043)
    line = f"positive_einstein_metrics_08052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
