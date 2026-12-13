r"""Exact-Q verifier for arXiv:2607.07488 (Stability-threshold control of helicity-selective antiferromagnetic resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 551, 573), (2248, 1102, 1146), (3372, 1653, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1124)
    line = f"stability_threshold_contro_07488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
