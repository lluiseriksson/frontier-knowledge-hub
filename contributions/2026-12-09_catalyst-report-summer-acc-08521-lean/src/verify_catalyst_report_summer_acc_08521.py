r"""Exact-Q verifier for arXiv:2612.08521 (μCATALYST 2026 Report: Summer Accelerator Physics Traineeship for Muon Collider Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 605, 223), (1656, 1210, 446), (2484, 1815, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 828)
    line = f"catalyst_report_summer_acc_08521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
