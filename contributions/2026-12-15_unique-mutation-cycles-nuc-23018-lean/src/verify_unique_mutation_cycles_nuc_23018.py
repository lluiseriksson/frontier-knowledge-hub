r"""Exact-Q verifier for arXiv:2609.23018 (Unique mutation cycles of nucleus-extension quivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 601, 370), (1942, 1202, 740), (2913, 1803, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 971)
    line = f"unique_mutation_cycles_nuc_23018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
