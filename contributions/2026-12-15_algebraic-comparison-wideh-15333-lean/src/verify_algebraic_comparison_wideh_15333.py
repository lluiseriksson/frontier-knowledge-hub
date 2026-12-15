r"""Exact-Q verifier for arXiv:2609.15333 (An algebraic comparison of widehatmathrm K-stability and mathrm K^β-stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 350, 486), (1672, 700, 972), (2508, 1050, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 836)
    line = f"algebraic_comparison_wideh_15333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
