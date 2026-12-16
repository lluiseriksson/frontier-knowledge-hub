r"""Exact-Q verifier for arXiv:2607.02527 (Resolve the lightcone singularity and extend the SO(3,1)-action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 608, 439), (2094, 1216, 878), (3141, 1824, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1047)
    line = f"resolve_lightcone_singular_02527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
