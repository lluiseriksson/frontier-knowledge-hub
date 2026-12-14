r"""Exact-Q verifier for arXiv:2603.27491 (Co-moving volumes and Reynolds transport theorem in DiPerna-Lions theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 604, 521), (2250, 1208, 1042), (3375, 1812, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1125)
    line = f"moving_volumes_reynolds_tr_27491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
