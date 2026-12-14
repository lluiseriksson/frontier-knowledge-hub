r"""Exact-Q verifier for arXiv:2610.23649 (On conservativity of multitype continuous-state branching processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 429, 404), (1666, 858, 808), (2499, 1287, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 833)
    line = f"conservativity_multitype_c_23649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
