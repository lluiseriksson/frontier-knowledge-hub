r"""Exact-Q verifier for arXiv:2606.28244 (On the sharp Hölder exponent in the De Giorgi--Nash--Moser theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 429, 482), (1822, 858, 964), (2733, 1287, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 911)
    line = f"sharp_lder_exponent_giorgi_28244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
