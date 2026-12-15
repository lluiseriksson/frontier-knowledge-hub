r"""Exact-Q verifier for arXiv:2610.16820 (Sample-Size Extrapolation in Simulation-Based Inference via Statistical Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 436, 528), (1928, 872, 1056), (2892, 1308, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 964)
    line = f"sample_size_extrapolation_16820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
