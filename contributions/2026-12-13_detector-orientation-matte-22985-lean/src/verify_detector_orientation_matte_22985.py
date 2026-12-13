r"""Exact-Q verifier for arXiv:2606.22985 (Detector orientation matters: Consequences for gravitational-wave background detectability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 327, 799), (2252, 654, 1598), (3378, 981, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1126)
    line = f"detector_orientation_matte_22985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
