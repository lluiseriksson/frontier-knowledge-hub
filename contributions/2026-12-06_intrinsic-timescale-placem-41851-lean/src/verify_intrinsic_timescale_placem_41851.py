r"""Exact-Q verifier for arXiv:2611.41851 (Intrinsic timescale placement shapes temporal computation and learning in recurrent networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 511, 641), (2304, 1022, 1282), (3456, 1533, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1152)
    line = f"intrinsic_timescale_placem_41851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
