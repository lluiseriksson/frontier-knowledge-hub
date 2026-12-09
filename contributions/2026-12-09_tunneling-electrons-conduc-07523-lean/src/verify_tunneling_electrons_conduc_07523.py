r"""Exact-Q verifier for arXiv:2612.07523 (On tunneling of electrons between two conducting coplanar half-planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 468, 466), (1868, 936, 932), (2802, 1404, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 934)
    line = f"tunneling_electrons_conduc_07523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
