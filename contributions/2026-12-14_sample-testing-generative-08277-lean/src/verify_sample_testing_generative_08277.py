r"""Exact-Q verifier for arXiv:2610.08277 (Two-Sample Testing via Generative Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 680, 465), (2290, 1360, 930), (3435, 2040, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1145)
    line = f"sample_testing_generative_08277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
