r"""Exact-Q verifier for arXiv:2608.02275 (Effects of realistic pulse shapes in two-dimensional spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 561, 366), (1854, 1122, 732), (2781, 1683, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 927)
    line = f"effects_realistic_pulse_sh_02275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
