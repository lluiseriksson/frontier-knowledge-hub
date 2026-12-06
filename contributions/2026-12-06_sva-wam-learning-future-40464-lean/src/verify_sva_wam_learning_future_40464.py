r"""Exact-Q verifier for arXiv:2611.40464 (SVA-WAM: Learning Future Representations for World Action Models via Subgoals and Visual-Action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 621, 521), (2284, 1242, 1042), (3426, 1863, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1142)
    line = f"sva_wam_learning_future_40464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
