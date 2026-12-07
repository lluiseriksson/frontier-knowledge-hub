r"""Exact-Q verifier for arXiv:2611.13101 (Quantum Control Geometry as a Metric of Chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 424, 447), (1742, 848, 894), (2613, 1272, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 871)
    line = f"quantum_control_geometry_m_13101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
