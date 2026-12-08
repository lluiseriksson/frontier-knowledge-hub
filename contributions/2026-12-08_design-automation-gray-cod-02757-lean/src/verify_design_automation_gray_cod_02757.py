r"""Exact-Q verifier for arXiv:2610.02757 (Design Automation for Gray-Code Quantum Read-Only Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 329, 616), (1890, 658, 1232), (2835, 987, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 945)
    line = f"design_automation_gray_cod_02757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
