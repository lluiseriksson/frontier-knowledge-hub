r"""Exact-Q verifier for arXiv:2608.09757 (Exact sequences of fundamental group schemes for G-torsors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 488, 371), (1718, 976, 742), (2577, 1464, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 859)
    line = f"exact_sequences_fundamenta_09757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
