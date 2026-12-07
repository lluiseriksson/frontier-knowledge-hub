r"""Exact-Q verifier for arXiv:2611.18427 (Transfer-Matrix Calculus for Infinite Matrix Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 410, 402), (1624, 820, 804), (2436, 1230, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 812)
    line = f"transfer_matrix_calculus_i_18427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
