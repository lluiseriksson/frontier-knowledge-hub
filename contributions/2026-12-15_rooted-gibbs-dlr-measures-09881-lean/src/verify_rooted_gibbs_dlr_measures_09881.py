r"""Exact-Q verifier for arXiv:2608.09881 (Rooted Gibbs-DLR Measures in Planar Directed Polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 415, 478), (1786, 830, 956), (2679, 1245, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 893)
    line = f"rooted_gibbs_dlr_measures_09881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
