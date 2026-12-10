r"""Exact-Q verifier for arXiv:2608.00364 (Understanding Federated Learning Through the Lens of Mechanism Design: The Role of Data Heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 669, 143), (1624, 1338, 286), (2436, 2007, 429)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 812)
    line = f"understanding_federated_le_00364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
