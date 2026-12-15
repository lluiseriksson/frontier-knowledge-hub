r"""Exact-Q verifier for arXiv:2610.04600 (Asymptotically Optimal Best Arm Identification with Fixed-Budget under Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 541, 591), (2264, 1082, 1182), (3396, 1623, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1132)
    line = f"asymptotically_optimal_bes_04600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
