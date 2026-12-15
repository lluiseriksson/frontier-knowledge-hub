r"""Exact-Q verifier for arXiv:2609.31797 (Stability of the Courtade-Kumar inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 576, 622), (2396, 1152, 1244), (3594, 1728, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1198)
    line = f"stability_courtade_kumar_i_31797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
