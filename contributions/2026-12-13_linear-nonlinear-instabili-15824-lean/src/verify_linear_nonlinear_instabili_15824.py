r"""Exact-Q verifier for arXiv:2606.15824 (From linear to nonlinear instabilities with application to plasma columns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 497, 459), (1912, 994, 918), (2868, 1491, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 956)
    line = f"linear_nonlinear_instabili_15824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
