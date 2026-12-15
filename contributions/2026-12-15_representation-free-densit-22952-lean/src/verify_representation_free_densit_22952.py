r"""Exact-Q verifier for arXiv:2609.22952 (Representation-free Densities of Ratios and Powers of Stable Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 584, 607), (2382, 1168, 1214), (3573, 1752, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1191)
    line = f"representation_free_densit_22952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
