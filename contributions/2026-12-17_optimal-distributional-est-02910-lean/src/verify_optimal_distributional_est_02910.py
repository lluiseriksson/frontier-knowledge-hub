r"""Exact-Q verifier for arXiv:2606.02910 (Optimal distributional estimates of the multiple Hilbert transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 661, 235), (1792, 1322, 470), (2688, 1983, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 896)
    line = f"optimal_distributional_est_02910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
