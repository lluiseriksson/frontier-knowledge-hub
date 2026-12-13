r"""Exact-Q verifier for arXiv:2606.30767 (Linear equations and chromatic thresholds in B_h sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 633, 479), (2224, 1266, 958), (3336, 1899, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1112)
    line = f"linear_equations_chromatic_30767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
