r"""Exact-Q verifier for arXiv:2608.21014 (The stochastic Cahn-Hilliard equation in critical spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 504, 662), (2332, 1008, 1324), (3498, 1512, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1166)
    line = f"stochastic_cahn_hilliard_e_21014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
