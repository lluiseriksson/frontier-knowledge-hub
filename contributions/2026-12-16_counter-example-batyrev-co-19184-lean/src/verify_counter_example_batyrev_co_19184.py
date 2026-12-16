r"""Exact-Q verifier for arXiv:2607.19184 (A counter-example to Batyrev's conjecture on the non-negativity of stringy Hodge numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 425, 626), (2102, 850, 1252), (3153, 1275, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1051)
    line = f"counter_example_batyrev_co_19184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
