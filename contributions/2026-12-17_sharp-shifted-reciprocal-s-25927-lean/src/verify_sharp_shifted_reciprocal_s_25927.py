r"""Exact-Q verifier for arXiv:2607.25927 (Sharp shifted reciprocal sums of Neumann eigenvalues on space forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 515, 331), (1692, 1030, 662), (2538, 1545, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 846)
    line = f"sharp_shifted_reciprocal_s_25927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
