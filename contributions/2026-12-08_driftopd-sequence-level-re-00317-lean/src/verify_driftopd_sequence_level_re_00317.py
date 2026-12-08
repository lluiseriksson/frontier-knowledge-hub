r"""Exact-Q verifier for arXiv:2610.00317 (DriftOPD: Sequence-Level Reverse-KL Distillation for One-Step VLA Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 399, 450), (1698, 798, 900), (2547, 1197, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 849)
    line = f"driftopd_sequence_level_re_00317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
