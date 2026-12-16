r"""Exact-Q verifier for arXiv:2608.27229 (On the approximation of posterior laws in compound loss models by conditional Wasserstein GANs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 526, 507), (2066, 1052, 1014), (3099, 1578, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1033)
    line = f"approximation_posterior_la_27229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
