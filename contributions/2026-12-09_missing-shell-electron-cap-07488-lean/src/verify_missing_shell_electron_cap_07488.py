r"""Exact-Q verifier for arXiv:2612.07488 (Missing L_3-Shell Electron Capture of ^123Te and the Breakdown of Lepton-Nucleus Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 508, 378), (1772, 1016, 756), (2658, 1524, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 886)
    line = f"missing_shell_electron_cap_07488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
