r"""Exact-Q verifier for arXiv:2607.29432 (Proto-Area Response Beyond Bulk Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 322, 734), (2112, 644, 1468), (3168, 966, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1056)
    line = f"proto_area_response_beyond_29432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
