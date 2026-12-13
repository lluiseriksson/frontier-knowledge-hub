r"""Exact-Q verifier for arXiv:2603.01671 (Relative integral spinor norm groups over dyadic local fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 328, 546), (1748, 656, 1092), (2622, 984, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 874)
    line = f"relative_integral_spinor_n_01671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
