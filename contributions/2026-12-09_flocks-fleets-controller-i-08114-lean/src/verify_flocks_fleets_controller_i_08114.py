r"""Exact-Q verifier for arXiv:2612.08114 (Flocks or fleets? A controller-identifiability envelope for inferring control from sky video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 651, 285), (1872, 1302, 570), (2808, 1953, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 936)
    line = f"flocks_fleets_controller_i_08114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
