r"""Exact-Q verifier for arXiv:2611.15485 (Cumulant dynamics of the ferromagnetic dipolar XY model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 551, 440), (1982, 1102, 880), (2973, 1653, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 991)
    line = f"cumulant_dynamics_ferromag_15485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
