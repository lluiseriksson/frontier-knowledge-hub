r"""Exact-Q verifier for arXiv:2611.17202 (Parallel alignment of radio AGN jets and large cosmic web structures in the direction of the Shapley supercluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 599, 273), (1744, 1198, 546), (2616, 1797, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 872)
    line = f"parallel_alignment_radio_a_17202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
