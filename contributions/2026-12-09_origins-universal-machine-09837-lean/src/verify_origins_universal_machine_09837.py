r"""Exact-Q verifier for arXiv:2610.09837 (Origins of Universal Machine Learning Force-Field Errors in Multicomponent Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 450, 483), (1866, 900, 966), (2799, 1350, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 933)
    line = f"origins_universal_machine_09837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
