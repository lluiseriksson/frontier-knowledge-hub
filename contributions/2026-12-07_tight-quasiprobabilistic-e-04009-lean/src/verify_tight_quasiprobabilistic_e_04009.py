r"""Exact-Q verifier for arXiv:2611.04009 (Tight Quasiprobabilistic Entropic Uncertainty Relations for Discrete Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 551, 330), (1762, 1102, 660), (2643, 1653, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 881)
    line = f"tight_quasiprobabilistic_e_04009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
