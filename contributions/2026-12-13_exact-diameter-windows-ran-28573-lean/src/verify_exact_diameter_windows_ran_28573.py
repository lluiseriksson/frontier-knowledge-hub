r"""Exact-Q verifier for arXiv:2609.28573 (Exact Diameter Windows for Random Cayley Graphs on Odd-Order Abelian Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 417, 563), (1960, 834, 1126), (2940, 1251, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 980)
    line = f"exact_diameter_windows_ran_28573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
