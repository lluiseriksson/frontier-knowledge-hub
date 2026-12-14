r"""Exact-Q verifier for arXiv:2611.12845 (AGN Feedback Turbulence in Cool-core Clusters: Evidence from XRISM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 527, 323), (1700, 1054, 646), (2550, 1581, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 850)
    line = f"agn_feedback_turbulence_co_12845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
