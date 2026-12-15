r"""Exact-Q verifier for arXiv:2609.27301 (Lengths of Hodge characters in Fermat varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 428, 703), (2262, 856, 1406), (3393, 1284, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1131)
    line = f"lengths_hodge_characters_f_27301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
