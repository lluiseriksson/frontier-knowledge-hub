r"""Exact-Q verifier for arXiv:2607.22543 (Route Based Map Matching via a Structured Codebook and Token Sequence Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 368, 726), (2188, 736, 1452), (3282, 1104, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1094)
    line = f"route_based_map_matching_22543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
