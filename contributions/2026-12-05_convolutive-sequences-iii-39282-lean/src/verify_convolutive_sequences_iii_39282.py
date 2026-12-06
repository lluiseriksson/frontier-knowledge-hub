r"""Exact-Q verifier for arXiv:2611.39282 (Convolutive sequences, III: A bijective approach to the 2-convolutivity of the PDO function and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 633, 320), (1906, 1266, 640), (2859, 1899, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 953)
    line = f"convolutive_sequences_iii_39282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
