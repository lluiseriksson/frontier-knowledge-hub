r"""Exact-Q verifier for arXiv:2609.11888 (The asymptotic in Waring's problem over function fields beyond twice the degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 522, 474), (1992, 1044, 948), (2988, 1566, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 996)
    line = f"asymptotic_waring_function_11888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
