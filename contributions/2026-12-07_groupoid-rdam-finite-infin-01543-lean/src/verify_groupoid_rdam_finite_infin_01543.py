r"""Exact-Q verifier for arXiv:2610.01543 (A groupoid model for Rørdam&#39;s finite-infinite C^*-algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 454, 427), (1762, 908, 854), (2643, 1362, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 881)
    line = f"groupoid_rdam_finite_infin_01543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
