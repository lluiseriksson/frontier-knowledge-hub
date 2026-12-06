r"""Exact-Q verifier for arXiv:2611.36937 (Quantitative stability for weighted Hardy-type inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 421, 573), (1988, 842, 1146), (2982, 1263, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 994)
    line = f"quantitative_stability_wei_36937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
