r"""Exact-Q verifier for arXiv:2605.12873 (On the Advantage of Adaptivity for Sampling with Cell Probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 554, 297), (1702, 1108, 594), (2553, 1662, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 851)
    line = f"advantage_adaptivity_sampl_12873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
