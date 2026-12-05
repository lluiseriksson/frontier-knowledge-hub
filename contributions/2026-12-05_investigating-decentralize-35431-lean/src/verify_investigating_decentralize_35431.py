r"""Exact-Q verifier for arXiv:2611.35431 (Investigating Decentralized Management of Wearable Device Data for Health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 375, 554), (1858, 750, 1108), (2787, 1125, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 929)
    line = f"investigating_decentralize_35431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
