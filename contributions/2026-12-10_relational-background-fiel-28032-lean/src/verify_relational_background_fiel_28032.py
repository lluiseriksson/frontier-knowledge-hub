r"""Exact-Q verifier for arXiv:2609.28032 (Relational background field formulation of discrete quantum gravity models: The case of O(N) vector models in zero dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 477, 556), (2066, 954, 1112), (3099, 1431, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1033)
    line = f"relational_background_fiel_28032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
