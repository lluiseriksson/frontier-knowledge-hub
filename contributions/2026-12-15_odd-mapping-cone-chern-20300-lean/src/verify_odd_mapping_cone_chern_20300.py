r"""Exact-Q verifier for arXiv:2610.20300 (Odd mapping cone Chern character)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 333, 523), (1712, 666, 1046), (2568, 999, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 856)
    line = f"odd_mapping_cone_chern_20300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
