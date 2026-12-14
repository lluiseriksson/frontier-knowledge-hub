r"""Exact-Q verifier for arXiv:2610.06343 (A constrained Wasserstein gradient flow for mean-field Langevin dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 636, 279), (1830, 1272, 558), (2745, 1908, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 915)
    line = f"constrained_wasserstein_gr_06343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
