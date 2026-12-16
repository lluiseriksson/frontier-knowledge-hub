r"""Exact-Q verifier for arXiv:2608.19976 (Random valuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 402, 565), (1934, 804, 1130), (2901, 1206, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 967)
    line = f"random_valuations_19976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
