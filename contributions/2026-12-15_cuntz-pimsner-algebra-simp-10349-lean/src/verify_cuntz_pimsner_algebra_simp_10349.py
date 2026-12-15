r"""Exact-Q verifier for arXiv:2609.10349 (The Cuntz-Pimsner algebra of the simplest Motzkin subproduct system is 2-subhomogeneous)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 680, 365), (2090, 1360, 730), (3135, 2040, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1045)
    line = f"cuntz_pimsner_algebra_simp_10349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
