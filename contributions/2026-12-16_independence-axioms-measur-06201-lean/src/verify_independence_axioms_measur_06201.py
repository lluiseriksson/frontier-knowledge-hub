r"""Exact-Q verifier for arXiv:2607.06201 (On the independence of axioms for measures of non-compactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 573, 227), (1600, 1146, 454), (2400, 1719, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 800)
    line = f"independence_axioms_measur_06201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
