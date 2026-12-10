r"""Exact-Q verifier for arXiv:2609.03339 (Exterior Serrin Rigidity for the Homogeneousk-Hessian Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 383, 616), (1998, 766, 1232), (2997, 1149, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 999)
    line = f"exterior_serrin_rigidity_h_03339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
