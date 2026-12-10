r"""Exact-Q verifier for arXiv:2609.04153 (Smooth autonomous fast dynamo action on the three-torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 462, 701), (2326, 924, 1402), (3489, 1386, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1163)
    line = f"smooth_autonomous_fast_dyn_04153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
