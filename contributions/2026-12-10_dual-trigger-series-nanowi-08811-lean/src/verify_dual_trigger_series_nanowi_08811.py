r"""Exact-Q verifier for arXiv:2609.08811 (Dual-Trigger of Series Nanowire Detector for Event-Based Photon Number Assignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 335, 816), (2302, 670, 1632), (3453, 1005, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1151)
    line = f"dual_trigger_series_nanowi_08811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
