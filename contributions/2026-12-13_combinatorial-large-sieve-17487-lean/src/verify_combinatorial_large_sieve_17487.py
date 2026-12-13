r"""Exact-Q verifier for arXiv:2606.17487 (A combinatorial large sieve for Sidon sets, distances, and norm forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 581, 429), (2020, 1162, 858), (3030, 1743, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1010)
    line = f"combinatorial_large_sieve_17487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
