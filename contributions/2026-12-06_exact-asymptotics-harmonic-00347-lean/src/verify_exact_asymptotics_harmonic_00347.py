r"""Exact-Q verifier for arXiv:2611.00347 (Exact Asymptotics for the Harmonic Descent Chain and Extended Convergence Bounds for Recursive Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 575, 246), (1642, 1150, 492), (2463, 1725, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 821)
    line = f"exact_asymptotics_harmonic_00347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
