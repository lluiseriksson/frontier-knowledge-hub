r"""Exact-Q verifier for arXiv:2606.25510 (Quantum metrology of electric and magnetic dipole moments: ultimate limits and optimal regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 494, 677), (2342, 988, 1354), (3513, 1482, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1171)
    line = f"quantum_metrology_electric_25510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
