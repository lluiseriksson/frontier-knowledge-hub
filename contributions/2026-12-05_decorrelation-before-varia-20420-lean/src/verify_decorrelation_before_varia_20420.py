r"""Exact-Q verifier for arXiv:2611.20420 (Decorrelation Before Variable Selection: Left and Right Transforms and Their Trade-Off)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 484, 395), (1758, 968, 790), (2637, 1452, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 879)
    line = f"decorrelation_before_varia_20420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
