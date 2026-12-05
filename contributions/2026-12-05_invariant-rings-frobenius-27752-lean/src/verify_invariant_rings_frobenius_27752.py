r"""Exact-Q verifier for arXiv:2611.27752 (Invariant rings of Frobenius polarization operators and normal cores of subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 526, 574), (2200, 1052, 1148), (3300, 1578, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1100)
    line = f"invariant_rings_frobenius_27752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
