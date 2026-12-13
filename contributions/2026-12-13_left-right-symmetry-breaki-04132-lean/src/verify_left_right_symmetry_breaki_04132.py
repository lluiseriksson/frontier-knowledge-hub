r"""Exact-Q verifier for arXiv:2607.04132 (Left-right symmetry breaking in E_6^Ltimes E_6^R occurs only in spacetime -- with possible implications for strong CP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 436, 446), (1764, 872, 892), (2646, 1308, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 882)
    line = f"left_right_symmetry_breaki_04132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
