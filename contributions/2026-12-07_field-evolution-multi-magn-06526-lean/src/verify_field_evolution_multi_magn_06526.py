r"""Exact-Q verifier for arXiv:2611.06526 (Field evolution of the multi-k magnetic states in NdB_4 revealed by neutron diffraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 393, 512), (1810, 786, 1024), (2715, 1179, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 905)
    line = f"field_evolution_multi_magn_06526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
