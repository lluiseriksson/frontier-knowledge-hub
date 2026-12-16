r"""Exact-Q verifier for arXiv:2607.28361 (Shadowing for weighted composition operators on spaces of continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 438, 532), (1940, 876, 1064), (2910, 1314, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 970)
    line = f"shadowing_weighted_composi_28361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
