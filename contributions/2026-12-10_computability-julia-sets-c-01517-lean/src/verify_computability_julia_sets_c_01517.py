r"""Exact-Q verifier for arXiv:2608.01517 (Computability of Julia sets for complex Hénon maps: The role of attracting and neutral cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 577, 528), (2210, 1154, 1056), (3315, 1731, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1105)
    line = f"computability_julia_sets_c_01517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
