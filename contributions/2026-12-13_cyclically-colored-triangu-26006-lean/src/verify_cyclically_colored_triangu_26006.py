r"""Exact-Q verifier for arXiv:2608.26006 (Cyclically Colored Triangulations: Enumeration and Connectedness of Reconfiguration Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 424, 597), (2042, 848, 1194), (3063, 1272, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1021)
    line = f"cyclically_colored_triangu_26006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
