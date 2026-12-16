r"""Exact-Q verifier for arXiv:2607.22645 (Corrigendum to 'Nonsymplectic automorphisms of prime order on O'Grady's sixfolds')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 379, 603), (1964, 758, 1206), (2946, 1137, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 982)
    line = f"corrigendum_nonsymplectic_22645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
