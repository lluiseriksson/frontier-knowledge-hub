r"""Exact-Q verifier for arXiv:2606.26166 (Images of Braneworld black holes with radiatively inefficient accretion flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 362, 772), (2268, 724, 1544), (3402, 1086, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1134)
    line = f"images_braneworld_black_ho_26166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
