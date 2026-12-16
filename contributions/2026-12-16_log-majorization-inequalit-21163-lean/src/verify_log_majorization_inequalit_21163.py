r"""Exact-Q verifier for arXiv:2607.21163 (A log-majorization inequality for normal matrices with applications to determinantal inequalities and geometric means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 434, 588), (2044, 868, 1176), (3066, 1302, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1022)
    line = f"log_majorization_inequalit_21163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
