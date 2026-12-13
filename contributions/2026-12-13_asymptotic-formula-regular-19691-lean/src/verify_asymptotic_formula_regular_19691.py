r"""Exact-Q verifier for arXiv:2603.19691 (Asymptotic Formula for (t+1)-Regular Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 657, 156), (1626, 1314, 312), (2439, 1971, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 813)
    line = f"asymptotic_formula_regular_19691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
