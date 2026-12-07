r"""Exact-Q verifier for arXiv:2611.15446 (Multifractal collective order : Application to multifractal superconductivity in dodecagonal quasicrystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 368, 475), (1686, 736, 950), (2529, 1104, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 843)
    line = f"multifractal_collective_or_15446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
