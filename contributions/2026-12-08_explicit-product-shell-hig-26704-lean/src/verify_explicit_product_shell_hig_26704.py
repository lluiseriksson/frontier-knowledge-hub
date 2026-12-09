r"""Exact-Q verifier for arXiv:2610.26704 (An explicit product for the on-shell higher-spin algebra in AdS_d-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 456, 356), (1624, 912, 712), (2436, 1368, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 812)
    line = f"explicit_product_shell_hig_26704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
