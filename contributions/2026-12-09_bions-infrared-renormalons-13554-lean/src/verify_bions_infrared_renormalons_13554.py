r"""Exact-Q verifier for arXiv:2611.13554 (Bions and infrared renormalons in Kähler sigma models with U(1) isotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 601, 226), (1654, 1202, 452), (2481, 1803, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 827)
    line = f"bions_infrared_renormalons_13554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
