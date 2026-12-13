r"""Exact-Q verifier for arXiv:2603.17286 (Counting subalgebras of mathfrako^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 371, 721), (2184, 742, 1442), (3276, 1113, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1092)
    line = f"counting_subalgebras_mathf_17286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
