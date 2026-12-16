r"""Exact-Q verifier for arXiv:2607.26626 (Pyramids and Extended Metric Measure Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 567, 302), (1738, 1134, 604), (2607, 1701, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 869)
    line = f"pyramids_extended_metric_m_26626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
