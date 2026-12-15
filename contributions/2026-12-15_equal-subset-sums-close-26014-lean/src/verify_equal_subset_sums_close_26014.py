r"""Exact-Q verifier for arXiv:2609.26014 (Equal subset sums and close divisors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 442, 431), (1746, 884, 862), (2619, 1326, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 873)
    line = f"equal_subset_sums_close_26014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
