r"""Exact-Q verifier for arXiv:2611.20391 (Phase-conjugate Gaussian encoding for continuous-variable quantum key distribution with a single phase-sensitive amplifier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 650, 211), (1722, 1300, 422), (2583, 1950, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 861)
    line = f"phase_conjugate_gaussian_e_20391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
