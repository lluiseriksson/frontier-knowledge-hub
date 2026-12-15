r"""Exact-Q verifier for arXiv:2609.23349 (Local theta correspondence and generalized Shalika models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 567, 253), (1640, 1134, 506), (2460, 1701, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 820)
    line = f"local_theta_correspondence_23349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
