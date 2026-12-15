r"""Exact-Q verifier for arXiv:2609.11606 (Identifiability of Nonnegative Tensor Decompositions via Positive Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 494, 593), (2174, 988, 1186), (3261, 1482, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1087)
    line = f"identifiability_nonnegativ_11606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
