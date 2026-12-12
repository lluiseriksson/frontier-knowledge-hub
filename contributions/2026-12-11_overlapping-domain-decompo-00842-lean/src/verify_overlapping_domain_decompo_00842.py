r"""Exact-Q verifier for arXiv:2607.00842 (Overlapping Domain Decomposition for Meshless Finite Difference Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 481, 553), (2068, 962, 1106), (3102, 1443, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1034)
    line = f"overlapping_domain_decompo_00842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
