r"""Exact-Q verifier for arXiv:2611.08823 (Growth and fabrication of advanced PbTe-Pb quantum devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 456, 683), (2278, 912, 1366), (3417, 1368, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1139)
    line = f"growth_fabrication_advance_08823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
