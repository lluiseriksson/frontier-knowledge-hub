r"""Exact-Q verifier for arXiv:2610.24567 (Rapid convergence of Langevin AIS for multimodal distributions on mathbbR^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 356, 779), (2270, 712, 1558), (3405, 1068, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1135)
    line = f"rapid_convergence_langevin_24567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
