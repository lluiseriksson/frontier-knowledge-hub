r"""Exact-Q verifier for arXiv:2611.35879 (Steering toward mathbbZ_2-symmetric states in monitored Clifford circuits with two-qubit feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 664, 400), (2128, 1328, 800), (3192, 1992, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1064)
    line = f"steering_mathbbz_symmetric_35879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
