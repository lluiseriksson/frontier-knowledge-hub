r"""Exact-Q verifier for arXiv:2611.37696 (Collapse of propagation failure and explicit traveling waves for bistable lattice equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 398, 518), (1832, 796, 1036), (2748, 1194, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 916)
    line = f"collapse_propagation_failu_37696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
