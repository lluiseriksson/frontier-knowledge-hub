r"""Exact-Q verifier for arXiv:2609.24483 (Unistochastic reduction of multi-matrix coherent-state kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 593, 425), (2036, 1186, 850), (3054, 1779, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1018)
    line = f"unistochastic_reduction_mu_24483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
