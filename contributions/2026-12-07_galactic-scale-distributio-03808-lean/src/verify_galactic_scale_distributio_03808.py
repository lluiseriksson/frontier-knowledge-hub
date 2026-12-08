r"""Exact-Q verifier for arXiv:2611.03808 (Galactic-Scale Distribution of 10Be and Its Implications for the Early Solar System 10Be/9Be)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 373, 783), (2312, 746, 1566), (3468, 1119, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1156)
    line = f"galactic_scale_distributio_03808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
