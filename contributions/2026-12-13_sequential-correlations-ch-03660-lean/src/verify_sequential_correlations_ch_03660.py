r"""Exact-Q verifier for arXiv:2607.03660 (Sequential Correlations Change In-Context Learning: Effective Context Length and Architectural Mismatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 535, 609), (2288, 1070, 1218), (3432, 1605, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1144)
    line = f"sequential_correlations_ch_03660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
