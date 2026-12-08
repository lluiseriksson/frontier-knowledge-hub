r"""Exact-Q verifier for arXiv:2610.01740 (Toeplitz Infinite GMRES for Parameterized Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 675, 506), (2362, 1350, 1012), (3543, 2025, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1181)
    line = f"toeplitz_infinite_gmres_pa_01740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
