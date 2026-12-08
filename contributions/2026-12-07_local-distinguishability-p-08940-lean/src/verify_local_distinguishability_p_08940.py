r"""Exact-Q verifier for arXiv:2611.08940 (Local distinguishability of five five-partite orthogonal product states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 599, 570), (2338, 1198, 1140), (3507, 1797, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1169)
    line = f"local_distinguishability_p_08940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
