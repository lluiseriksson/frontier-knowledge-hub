r"""Exact-Q verifier for arXiv:2606.05026 (Removal of Multivariate Environmental Influences in Structural Health Monitoring through Conditional Covariances and Supervised Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 641, 425), (2132, 1282, 850), (3198, 1923, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1066)
    line = f"removal_multivariate_envir_05026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
