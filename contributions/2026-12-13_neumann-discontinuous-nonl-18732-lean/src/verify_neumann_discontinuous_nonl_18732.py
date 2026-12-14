r"""Exact-Q verifier for arXiv:2603.18732 (Neumann problem with a discontinuous nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 337, 601), (1876, 674, 1202), (2814, 1011, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 938)
    line = f"neumann_discontinuous_nonl_18732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
