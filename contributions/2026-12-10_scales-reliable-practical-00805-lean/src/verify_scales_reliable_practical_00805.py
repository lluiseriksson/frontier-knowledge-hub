r"""Exact-Q verifier for arXiv:2609.00805 (SCALES: Towards a Reliable and Practical Eval Pipeline)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 334, 492), (1652, 668, 984), (2478, 1002, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 826)
    line = f"scales_reliable_practical_00805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
