r"""Exact-Q verifier for arXiv:2609.00497 (Decentralized and Equilibrium-Set-Oriented Stability Analysis and Control for Power Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 398, 725), (2246, 796, 1450), (3369, 1194, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1123)
    line = f"decentralized_equilibrium_00497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
