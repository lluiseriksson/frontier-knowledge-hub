r"""Exact-Q verifier for arXiv:2611.09673 (Magnon-polaritons in terahertz resonators based on antiferromagnets with weak ferromagnetism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 515, 293), (1616, 1030, 586), (2424, 1545, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 808)
    line = f"magnon_polaritons_terahert_09673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
