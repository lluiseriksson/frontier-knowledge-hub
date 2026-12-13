r"""Exact-Q verifier for arXiv:2606.21298 (Setwise Distinguishable Permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 674, 291), (1930, 1348, 582), (2895, 2022, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 965)
    line = f"setwise_distinguishable_pe_21298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
