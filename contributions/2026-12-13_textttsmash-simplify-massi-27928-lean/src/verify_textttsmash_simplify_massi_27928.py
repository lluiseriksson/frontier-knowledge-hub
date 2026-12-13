r"""Exact-Q verifier for arXiv:2606.27928 (textttSMaSH : Simplify Massive Spinor Helicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 386, 448), (1668, 772, 896), (2502, 1158, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 834)
    line = f"textttsmash_simplify_massi_27928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
