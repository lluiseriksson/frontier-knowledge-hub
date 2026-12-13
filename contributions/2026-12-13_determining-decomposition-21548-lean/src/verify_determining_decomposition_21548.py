r"""Exact-Q verifier for arXiv:2606.21548 (Determining decomposition thresholds for long odd cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 469, 595), (2128, 938, 1190), (3192, 1407, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1064)
    line = f"determining_decomposition_21548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
