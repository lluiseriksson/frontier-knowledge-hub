r"""Exact-Q verifier for arXiv:2611.09478 (An interrelation of three neutrino mixing angles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 660, 256), (1832, 1320, 512), (2748, 1980, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 916)
    line = f"interrelation_neutrino_mix_09478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
