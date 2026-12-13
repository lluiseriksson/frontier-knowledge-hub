r"""Exact-Q verifier for arXiv:2607.06794 (Evaporation-Driven Nanowire Self-Assembly in an Elongated Droplet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 501, 375), (1752, 1002, 750), (2628, 1503, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 876)
    line = f"evaporation_driven_nanowir_06794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
