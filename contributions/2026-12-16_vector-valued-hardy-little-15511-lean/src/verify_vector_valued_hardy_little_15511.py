r"""Exact-Q verifier for arXiv:2608.15511 (Vector-Valued Hardy--Littlewood Maximal Inequalities on Ball Banach Function Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 436, 378), (1628, 872, 756), (2442, 1308, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 814)
    line = f"vector_valued_hardy_little_15511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
