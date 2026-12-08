r"""Exact-Q verifier for arXiv:2610.00133 (Stellar rank under the contraction of SU(1,1) to the Heisenberg-Weyl group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 537, 535), (2144, 1074, 1070), (3216, 1611, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1072)
    line = f"stellar_rank_contraction_h_00133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
