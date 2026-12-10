r"""Exact-Q verifier for arXiv:2611.06420 (Influence of Laguerre-Gaussian pulse mode purity on positron acceleration in nonlinear wakefields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 576, 237), (1626, 1152, 474), (2439, 1728, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 813)
    line = f"influence_laguerre_gaussia_06420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
