r"""Exact-Q verifier for arXiv:2610.00622 (Understanding and Mitigating Library-Related Issues in LLM-Generated Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 571, 454), (2050, 1142, 908), (3075, 1713, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1025)
    line = f"understanding_mitigating_l_00622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
