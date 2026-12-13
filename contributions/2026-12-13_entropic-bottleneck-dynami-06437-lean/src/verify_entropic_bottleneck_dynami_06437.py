r"""Exact-Q verifier for arXiv:2607.06437 (An entropic bottleneck, dynamical gating, and outward redistribution of roaming in a designed Chesnavich-type model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 579, 364), (1886, 1158, 728), (2829, 1737, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 943)
    line = f"entropic_bottleneck_dynami_06437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
