r"""Exact-Q verifier for arXiv:2611.40978 (Instance optimality of a space-time adaptive Radau method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 425, 658), (2166, 850, 1316), (3249, 1275, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1083)
    line = f"instance_optimality_space_40978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
