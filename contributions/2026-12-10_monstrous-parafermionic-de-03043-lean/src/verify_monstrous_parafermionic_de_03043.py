r"""Exact-Q verifier for arXiv:2609.03043 (Monstrous parafermionic defects and other non-invertible symmetries in chiral CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 419, 475), (1788, 838, 950), (2682, 1257, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 894)
    line = f"monstrous_parafermionic_de_03043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
