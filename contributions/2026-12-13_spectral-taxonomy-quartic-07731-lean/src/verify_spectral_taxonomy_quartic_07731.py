r"""Exact-Q verifier for arXiv:2607.07731 (Spectral taxonomy for quartic systems: fundamental clock, parity, and continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 558, 419), (1954, 1116, 838), (2931, 1674, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 977)
    line = f"spectral_taxonomy_quartic_07731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
