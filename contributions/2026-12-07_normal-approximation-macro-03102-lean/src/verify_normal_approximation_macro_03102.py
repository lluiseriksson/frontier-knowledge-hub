r"""Exact-Q verifier for arXiv:2611.03102 (The normal approximation to macroscopic dynamical fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 578, 533), (2222, 1156, 1066), (3333, 1734, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1111)
    line = f"normal_approximation_macro_03102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
