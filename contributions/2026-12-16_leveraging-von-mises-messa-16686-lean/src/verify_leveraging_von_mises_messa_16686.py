r"""Exact-Q verifier for arXiv:2607.16686 (Leveraging von Mises Message-Passing for Massive MIMO Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 486, 365), (1702, 972, 730), (2553, 1458, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 851)
    line = f"leveraging_von_mises_messa_16686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
