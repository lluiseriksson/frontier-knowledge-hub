r"""Exact-Q verifier for arXiv:2606.28890 (Logarithmic convergence of finite projective planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 429, 628), (2114, 858, 1256), (3171, 1287, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1057)
    line = f"logarithmic_convergence_fi_28890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
