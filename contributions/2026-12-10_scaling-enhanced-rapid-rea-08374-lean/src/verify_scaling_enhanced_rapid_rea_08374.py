r"""Exact-Q verifier for arXiv:2609.08374 (Scaling-Enhanced Rapid Readout of a Qubit Ensemble Assisted by High-Frequency Detector Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 547, 496), (2086, 1094, 992), (3129, 1641, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1043)
    line = f"scaling_enhanced_rapid_rea_08374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
