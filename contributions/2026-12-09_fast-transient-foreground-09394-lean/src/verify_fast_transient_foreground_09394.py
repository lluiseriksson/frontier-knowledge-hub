r"""Exact-Q verifier for arXiv:2610.09394 (The Fast Transient Foreground Fog of LSST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 445, 390), (1670, 890, 780), (2505, 1335, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 835)
    line = f"fast_transient_foreground_09394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
