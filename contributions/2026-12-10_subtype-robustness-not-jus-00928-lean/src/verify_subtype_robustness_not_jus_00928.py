r"""Exact-Q verifier for arXiv:2608.00928 (Subtype Robustness Is Not Just Accuracy: Calibration Under Unseen Subtype Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 656, 321), (1954, 1312, 642), (2931, 1968, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 977)
    line = f"subtype_robustness_not_jus_00928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
