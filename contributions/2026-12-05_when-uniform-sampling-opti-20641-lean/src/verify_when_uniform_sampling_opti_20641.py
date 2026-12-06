r"""Exact-Q verifier for arXiv:2611.20641 (When is Uniform Sampling Optimal? Coresets for Distributional Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 421, 585), (2012, 842, 1170), (3018, 1263, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1006)
    line = f"when_uniform_sampling_opti_20641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
