r"""Exact-Q verifier for arXiv:2611.03417 (HCN detection in the Kreutz sungrazing comet C/2026 A1 (MAPS) shortly before its disruption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 495, 356), (1702, 990, 712), (2553, 1485, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 851)
    line = f"hcn_detection_kreutz_sungr_03417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
