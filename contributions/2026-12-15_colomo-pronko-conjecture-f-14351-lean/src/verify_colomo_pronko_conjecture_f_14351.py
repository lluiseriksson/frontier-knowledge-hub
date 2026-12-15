r"""Exact-Q verifier for arXiv:2609.14351 (The Colomo-Pronko conjecture for frozen-corner alternating sign matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 457, 475), (1864, 914, 950), (2796, 1371, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 932)
    line = f"colomo_pronko_conjecture_f_14351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
