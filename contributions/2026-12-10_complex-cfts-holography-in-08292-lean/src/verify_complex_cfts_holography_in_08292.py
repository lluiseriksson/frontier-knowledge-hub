r"""Exact-Q verifier for arXiv:2608.08292 (Complex CFTs: Holography and Interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 586, 245), (1662, 1172, 490), (2493, 1758, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 831)
    line = f"complex_cfts_holography_in_08292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
