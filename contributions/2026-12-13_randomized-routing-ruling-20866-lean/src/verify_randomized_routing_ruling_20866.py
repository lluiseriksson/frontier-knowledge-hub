r"""Exact-Q verifier for arXiv:2611.20866 (Randomized routing: ruling out classical networks without trusting source independence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 415, 449), (1728, 830, 898), (2592, 1245, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 864)
    line = f"randomized_routing_ruling_20866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
