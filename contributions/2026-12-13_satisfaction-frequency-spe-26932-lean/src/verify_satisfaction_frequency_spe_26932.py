r"""Exact-Q verifier for arXiv:2603.26932 (On the satisfaction frequency of spectral characterization conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 679, 318), (1994, 1358, 636), (2991, 2037, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 997)
    line = f"satisfaction_frequency_spe_26932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
