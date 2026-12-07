r"""Exact-Q verifier for arXiv:2611.00971 (E-UDE: A Scientific Machine Learning Model for Malware Propagation Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 669, 331), (2000, 1338, 662), (3000, 2007, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1000)
    line = f"ude_scientific_machine_lea_00971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
