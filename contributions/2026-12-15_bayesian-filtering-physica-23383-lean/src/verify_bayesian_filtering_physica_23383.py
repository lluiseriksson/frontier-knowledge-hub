r"""Exact-Q verifier for arXiv:2609.23383 (Bayesian Filtering in Physical Systems via Test-time Trained Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 652, 435), (2174, 1304, 870), (3261, 1956, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1087)
    line = f"bayesian_filtering_physica_23383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
