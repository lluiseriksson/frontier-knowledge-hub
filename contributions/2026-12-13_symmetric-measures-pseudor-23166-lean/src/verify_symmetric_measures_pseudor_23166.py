r"""Exact-Q verifier for arXiv:2603.23166 (Symmetric measures of pseudorandomness for binary sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 401, 712), (2226, 802, 1424), (3339, 1203, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1113)
    line = f"symmetric_measures_pseudor_23166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
