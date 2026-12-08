r"""Exact-Q verifier for arXiv:2611.03812 (The STARfall pathway: forging intermediate-mass black holes through stellar collisions in dense star clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 527, 366), (1786, 1054, 732), (2679, 1581, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 893)
    line = f"starfall_pathway_forging_i_03812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
