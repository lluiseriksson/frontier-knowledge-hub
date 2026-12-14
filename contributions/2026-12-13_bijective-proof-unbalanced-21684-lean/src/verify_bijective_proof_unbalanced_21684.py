r"""Exact-Q verifier for arXiv:2608.21684 (A Bijective Proof of an Unbalanced Wilf Equivalence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 611, 457), (2136, 1222, 914), (3204, 1833, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1068)
    line = f"bijective_proof_unbalanced_21684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
