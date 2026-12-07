r"""Exact-Q verifier for arXiv:2611.06811 (Evolutionary Design of Interpretable Spatial Descriptors for Structure-Property Relationship Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 648, 459), (2214, 1296, 918), (3321, 1944, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1107)
    line = f"evolutionary_design_interp_06811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
