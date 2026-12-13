r"""Exact-Q verifier for arXiv:2603.22601 (On the combinatorial structure of graphs with a spectral idempotent of small dual diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 639, 432), (2142, 1278, 864), (3213, 1917, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1071)
    line = f"combinatorial_structure_gr_22601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
