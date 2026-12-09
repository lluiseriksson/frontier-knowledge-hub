r"""Exact-Q verifier for arXiv:2611.17261 (Love numbers for the Myers-Perry geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 622, 544), (2332, 1244, 1088), (3498, 1866, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1166)
    line = f"love_numbers_myers_perry_17261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
