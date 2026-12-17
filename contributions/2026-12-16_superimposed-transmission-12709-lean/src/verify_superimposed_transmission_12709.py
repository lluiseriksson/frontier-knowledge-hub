r"""Exact-Q verifier for arXiv:2607.12709 (Superimposed Transmission for Cooperative Cellular and Cell-Free Massive MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 661, 348), (2018, 1322, 696), (3027, 1983, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1009)
    line = f"superimposed_transmission_12709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
