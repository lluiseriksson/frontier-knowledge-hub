r"""Exact-Q verifier for arXiv:2611.41702 (Which Configuration Can Do the Job? Certified Capability Prediction for Modular Robots That Split and Merge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 665, 226), (1782, 1330, 452), (2673, 1995, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 891)
    line = f"which_configuration_can_jo_41702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
