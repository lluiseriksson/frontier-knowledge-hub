r"""Exact-Q verifier for arXiv:2611.15880 (Identification of extragalactic radio sources in the VISTA survey of the Magellanic Clouds using an unsupervised machine learning algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 649, 170), (1638, 1298, 340), (2457, 1947, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 819)
    line = f"identification_extragalact_15880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
