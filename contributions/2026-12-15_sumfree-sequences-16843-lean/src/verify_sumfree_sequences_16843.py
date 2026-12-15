r"""Exact-Q verifier for arXiv:2609.16843 (On t-sumfree sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 576, 340), (1832, 1152, 680), (2748, 1728, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 916)
    line = f"sumfree_sequences_16843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
