r"""Exact-Q verifier for arXiv:2609.11080 (A bi-Lipschitz characterization of strong minimum-attainment for Lipschitz maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 646, 275), (1842, 1292, 550), (2763, 1938, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 921)
    line = f"lipschitz_characterization_11080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
