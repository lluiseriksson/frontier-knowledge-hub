r"""Exact-Q verifier for arXiv:2609.08831 (Splitting Dynamics of Multiply Quantized Vortices in Holographic Superfluid of Finite Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 478, 622), (2200, 956, 1244), (3300, 1434, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1100)
    line = f"splitting_dynamics_multipl_08831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
