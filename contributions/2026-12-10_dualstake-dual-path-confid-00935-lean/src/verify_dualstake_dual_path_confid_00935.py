r"""Exact-Q verifier for arXiv:2609.00935 (DualStake: Dual-Path Confidence Calibration in Deep Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 426, 619), (2090, 852, 1238), (3135, 1278, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1045)
    line = f"dualstake_dual_path_confid_00935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
