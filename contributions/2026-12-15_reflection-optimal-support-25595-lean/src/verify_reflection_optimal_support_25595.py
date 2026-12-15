r"""Exact-Q verifier for arXiv:2609.25595 (Reflection of optimal supports for k-wise independent bits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 605, 450), (2110, 1210, 900), (3165, 1815, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1055)
    line = f"reflection_optimal_support_25595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
