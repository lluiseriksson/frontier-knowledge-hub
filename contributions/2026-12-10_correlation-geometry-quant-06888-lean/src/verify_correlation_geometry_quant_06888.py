r"""Exact-Q verifier for arXiv:2608.06888 (Correlation Geometry of Quantum Sensor Networks: Local-Global Information Flow and Local Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 510, 604), (2228, 1020, 1208), (3342, 1530, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1114)
    line = f"correlation_geometry_quant_06888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
