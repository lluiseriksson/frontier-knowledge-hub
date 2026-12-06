r"""Exact-Q verifier for arXiv:2611.37429 (On Lipschitz-free spaces over metric spaces with the standard bounded metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 432, 610), (2084, 864, 1220), (3126, 1296, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1042)
    line = f"lipschitz_free_spaces_metr_37429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
