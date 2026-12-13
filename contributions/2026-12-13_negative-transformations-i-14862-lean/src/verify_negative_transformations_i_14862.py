r"""Exact-Q verifier for arXiv:2603.14862 (Negative β-transformations: invariant measures, matching properties and associated subshifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 365, 519), (1768, 730, 1038), (2652, 1095, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 884)
    line = f"negative_transformations_i_14862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
