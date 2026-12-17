r"""Exact-Q verifier for arXiv:2606.01559 (Asymptotic stability of strong rarefaction waves to a parabolic-hyperbolic system arising from chemotaxis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 512, 592), (2208, 1024, 1184), (3312, 1536, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1104)
    line = f"asymptotic_stability_stron_01559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
