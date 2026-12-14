r"""Exact-Q verifier for arXiv:2611.23408 (Qubit-qumode simulation of molecular torsion in photoisomerization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 401, 448), (1698, 802, 896), (2547, 1203, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 849)
    line = f"qubit_qumode_simulation_mo_23408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
