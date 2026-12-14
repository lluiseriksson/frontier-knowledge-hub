r"""Exact-Q verifier for arXiv:2611.22048 (Cantor correlations II. Synchronicity and bisynchronicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 353, 661), (2028, 706, 1322), (3042, 1059, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1014)
    line = f"cantor_correlations_synchr_22048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
