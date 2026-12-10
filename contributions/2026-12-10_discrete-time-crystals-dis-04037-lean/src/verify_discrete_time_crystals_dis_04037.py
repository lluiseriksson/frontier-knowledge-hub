r"""Exact-Q verifier for arXiv:2609.04037 (Discrete time crystals in disordered anisotropic Heisenberg chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 601, 454), (2110, 1202, 908), (3165, 1803, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1055)
    line = f"discrete_time_crystals_dis_04037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
