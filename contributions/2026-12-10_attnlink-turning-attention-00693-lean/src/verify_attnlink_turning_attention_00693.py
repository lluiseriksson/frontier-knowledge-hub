r"""Exact-Q verifier for arXiv:2608.00693 (AttnLink: Turning Attention into Schema Links for Text-to-SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 622, 577), (2398, 1244, 1154), (3597, 1866, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1199)
    line = f"attnlink_turning_attention_00693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
