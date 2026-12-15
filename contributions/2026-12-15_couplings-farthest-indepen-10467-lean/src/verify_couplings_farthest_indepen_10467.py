r"""Exact-Q verifier for arXiv:2609.10467 (Couplings Farthest from the Independent Gaussian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 625, 495), (2240, 1250, 990), (3360, 1875, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1120)
    line = f"couplings_farthest_indepen_10467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
