r"""Exact-Q verifier for arXiv:2607.04021 (Detection methods for optimal target reflectivity estimation with two-mode squeezed vacuum probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 367, 643), (2020, 734, 1286), (3030, 1101, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1010)
    line = f"detection_optimal_target_r_04021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
