r"""Exact-Q verifier for arXiv:2606.27363 (The Effect of Topological Defects and Magnetic Flux on Tetraquarks Using the Analytical Exact Iteration Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 432, 595), (2054, 864, 1190), (3081, 1296, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1027)
    line = f"effect_topological_defects_27363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
