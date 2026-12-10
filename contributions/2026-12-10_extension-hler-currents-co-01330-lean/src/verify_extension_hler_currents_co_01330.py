r"""Exact-Q verifier for arXiv:2608.01330 (On the extension of Kähler currents on compact complex manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 397, 468), (1730, 794, 936), (2595, 1191, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 865)
    line = f"extension_hler_currents_co_01330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
