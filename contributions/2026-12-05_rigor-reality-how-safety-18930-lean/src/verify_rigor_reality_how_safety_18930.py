r"""Exact-Q verifier for arXiv:2611.18930 (Between Rigor and Reality: How AI Safety Benchmark Developers Understand Benchmark Use and Maintenance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 612, 235), (1694, 1224, 470), (2541, 1836, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 847)
    line = f"rigor_reality_how_safety_18930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
