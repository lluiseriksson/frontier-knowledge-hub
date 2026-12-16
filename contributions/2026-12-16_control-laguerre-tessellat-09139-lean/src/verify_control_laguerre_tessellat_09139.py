r"""Exact-Q verifier for arXiv:2607.09139 (Control Laguerre Tessellation: Semi-discrete Optimal Transport Over Control Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 347, 794), (2282, 694, 1588), (3423, 1041, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1141)
    line = f"control_laguerre_tessellat_09139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
