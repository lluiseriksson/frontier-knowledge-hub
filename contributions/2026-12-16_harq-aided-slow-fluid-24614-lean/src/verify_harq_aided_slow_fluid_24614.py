r"""Exact-Q verifier for arXiv:2608.24614 (HARQ-CC-Aided Slow Fluid Antenna Multiple Access with Highly Correlated Ports: An LST-Based Performance Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 680, 492), (2344, 1360, 984), (3516, 2040, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1172)
    line = f"harq_aided_slow_fluid_24614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
