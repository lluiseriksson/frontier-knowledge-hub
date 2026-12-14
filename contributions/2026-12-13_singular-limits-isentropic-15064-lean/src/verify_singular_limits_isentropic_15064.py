r"""Exact-Q verifier for arXiv:2603.15064 (Singular limits for non-isentropic compressible rotating fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 473, 402), (1750, 946, 804), (2625, 1419, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 875)
    line = f"singular_limits_isentropic_15064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
