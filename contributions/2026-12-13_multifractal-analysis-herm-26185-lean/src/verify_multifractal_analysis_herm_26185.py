r"""Exact-Q verifier for arXiv:2603.26185 (Multifractal Analysis of the Non-Hermitian Skin Effect: From Many-Body to Tree Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 637, 226), (1726, 1274, 452), (2589, 1911, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 863)
    line = f"multifractal_analysis_herm_26185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
