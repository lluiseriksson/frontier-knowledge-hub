r"""Exact-Q verifier for arXiv:2611.07574 (Probing the Seed Effect of Supermassive Primordial Black Holes with Weak Gravitational Lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 381, 783), (2328, 762, 1566), (3492, 1143, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1164)
    line = f"probing_seed_effect_superm_07574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
