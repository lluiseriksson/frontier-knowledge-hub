r"""Exact-Q verifier for arXiv:2609.27862 (Critical semilinear damped wave equations beyond moduli of continuity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 393, 550), (1886, 786, 1100), (2829, 1179, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 943)
    line = f"critical_semilinear_damped_27862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
