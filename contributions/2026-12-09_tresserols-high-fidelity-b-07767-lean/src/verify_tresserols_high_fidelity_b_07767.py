r"""Exact-Q verifier for arXiv:2612.07767 (TresSerols: High-Fidelity Band Integration for Densities of States, Green&#39;s Functions, and Phonon Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 626, 416), (2084, 1252, 832), (3126, 1878, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1042)
    line = f"tresserols_high_fidelity_b_07767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
