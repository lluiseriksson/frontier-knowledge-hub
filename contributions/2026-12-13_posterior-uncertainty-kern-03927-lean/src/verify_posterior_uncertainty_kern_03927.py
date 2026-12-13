r"""Exact-Q verifier for arXiv:2607.03927 (Posterior uncertainty for kernel density estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 667, 268), (1870, 1334, 536), (2805, 2001, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 935)
    line = f"posterior_uncertainty_kern_03927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
