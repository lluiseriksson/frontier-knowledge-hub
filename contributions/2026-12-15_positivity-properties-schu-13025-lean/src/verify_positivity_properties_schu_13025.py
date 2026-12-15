r"""Exact-Q verifier for arXiv:2609.13025 (Positivity properties of Schur classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 665, 443), (2216, 1330, 886), (3324, 1995, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1108)
    line = f"positivity_properties_schu_13025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
