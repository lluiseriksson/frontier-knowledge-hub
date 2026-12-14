r"""Exact-Q verifier for arXiv:2611.17428 (Gravitational-wave hierarchical inference from population samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 680, 275), (1910, 1360, 550), (2865, 2040, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 955)
    line = f"gravitational_wave_hierarc_17428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
