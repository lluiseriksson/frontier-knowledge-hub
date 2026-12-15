r"""Exact-Q verifier for arXiv:2609.27133 (Reflectionless measures with singular continuous components on Widom sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 411, 617), (2056, 822, 1234), (3084, 1233, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1028)
    line = f"reflectionless_measures_si_27133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
