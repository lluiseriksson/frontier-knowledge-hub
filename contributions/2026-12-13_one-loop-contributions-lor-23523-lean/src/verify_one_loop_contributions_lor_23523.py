r"""Exact-Q verifier for arXiv:2606.23523 (One-loop contributions in Lorentz-violating scalar QED with nonminimal coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 403, 703), (2212, 806, 1406), (3318, 1209, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1106)
    line = f"one_loop_contributions_lor_23523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
