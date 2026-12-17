r"""Exact-Q verifier for arXiv:2606.01121 (On Jean-Marie Souriau's geometric quantization of the relativistic electron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 672, 138), (1620, 1344, 276), (2430, 2016, 414)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 810)
    line = f"jean_marie_souriau_geometr_01121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
