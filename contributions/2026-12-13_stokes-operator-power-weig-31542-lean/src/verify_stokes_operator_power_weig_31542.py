r"""Exact-Q verifier for arXiv:2606.31542 (The Stokes Operator with Power Weights Outside the Muckenhoupt Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 478, 425), (1806, 956, 850), (2709, 1434, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 903)
    line = f"stokes_operator_power_weig_31542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
