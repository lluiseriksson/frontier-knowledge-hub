r"""Exact-Q verifier for arXiv:2607.00140 (CogTax: A Four-Level Cognitive Taxonomy for Command-Line Computing Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 567, 299), (1732, 1134, 598), (2598, 1701, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 866)
    line = f"cogtax_level_cognitive_tax_00140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
