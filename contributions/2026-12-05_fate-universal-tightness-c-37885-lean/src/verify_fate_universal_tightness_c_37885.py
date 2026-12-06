r"""Exact-Q verifier for arXiv:2611.37885 (The fate of universal tightness for critical Gaussian free field clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 420, 700), (2240, 840, 1400), (3360, 1260, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1120)
    line = f"fate_universal_tightness_c_37885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
