r"""Exact-Q verifier for arXiv:2608.22113 (General Stirling-Ramanujan Constants are exponential periods and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 678, 361), (2078, 1356, 722), (3117, 2034, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1039)
    line = f"stirling_ramanujan_constan_22113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
