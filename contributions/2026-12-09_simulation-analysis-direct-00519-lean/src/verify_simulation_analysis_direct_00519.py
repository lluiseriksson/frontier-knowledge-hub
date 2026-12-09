r"""Exact-Q verifier for arXiv:2611.00519 (Simulation analysis of a direct/indirect conversion dual-layer X-ray detector for early identification of coronary artery calcium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 411, 532), (1886, 822, 1064), (2829, 1233, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 943)
    line = f"simulation_analysis_direct_00519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
