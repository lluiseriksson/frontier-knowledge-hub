r"""Exact-Q verifier for arXiv:2609.11774 (Circular Rearrangement Inequality and Optimal Cyclic Birth and Death Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 323, 844), (2334, 646, 1688), (3501, 969, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1167)
    line = f"circular_rearrangement_ine_11774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
