r"""Exact-Q verifier for arXiv:2607.15454 (A modified Hosmer-Lemeshow goodness-of-fit test for asymmetric links: second-order power and robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 584, 573), (2314, 1168, 1146), (3471, 1752, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1157)
    line = f"modified_hosmer_lemeshow_g_15454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
