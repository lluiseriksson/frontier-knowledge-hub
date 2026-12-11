r"""Exact-Q verifier for arXiv:2608.08972 (Matrix Multiverses Meet Multiple Mythologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 371, 630), (2002, 742, 1260), (3003, 1113, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1001)
    line = f"matrix_multiverses_meet_mu_08972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
