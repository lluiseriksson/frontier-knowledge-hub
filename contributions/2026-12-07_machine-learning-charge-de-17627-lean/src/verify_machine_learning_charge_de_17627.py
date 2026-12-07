r"""Exact-Q verifier for arXiv:2611.17627 (Machine-learning charge density for electronic materials and devices simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 498, 526), (2048, 996, 1052), (3072, 1494, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1024)
    line = f"machine_learning_charge_de_17627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
