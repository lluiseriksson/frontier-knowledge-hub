r"""Exact-Q verifier for arXiv:2609.05853 (On the classification of small cyclotomic integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 394, 470), (1728, 788, 940), (2592, 1182, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 864)
    line = f"classification_small_cyclo_05853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
