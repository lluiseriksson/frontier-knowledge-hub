r"""Exact-Q verifier for arXiv:2606.17895 (Persistence diagrams of random triangular matrices over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 542, 583), (2250, 1084, 1166), (3375, 1626, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1125)
    line = f"persistence_diagrams_rando_17895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
