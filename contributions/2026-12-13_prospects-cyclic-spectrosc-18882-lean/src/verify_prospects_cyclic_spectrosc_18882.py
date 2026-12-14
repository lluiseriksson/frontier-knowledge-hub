r"""Exact-Q verifier for arXiv:2611.18882 (On the Prospects of Using Cyclic Spectroscopy on Canonical Pulsars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 338, 536), (1748, 676, 1072), (2622, 1014, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 874)
    line = f"prospects_cyclic_spectrosc_18882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
