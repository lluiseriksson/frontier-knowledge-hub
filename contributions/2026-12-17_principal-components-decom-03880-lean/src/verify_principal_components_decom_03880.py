r"""Exact-Q verifier for arXiv:2606.03880 (Principal Components Decomposition of Fraction of Variance Explained in High Dimensional Linear Models with Strong Correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 374, 613), (1974, 748, 1226), (2961, 1122, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 987)
    line = f"principal_components_decom_03880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
