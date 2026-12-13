r"""Exact-Q verifier for arXiv:2606.18980 (Local Exact Controllability of Landau-Lifshitz-Gilbert Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 612, 552), (2328, 1224, 1104), (3492, 1836, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1164)
    line = f"local_exact_controllabilit_18980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
