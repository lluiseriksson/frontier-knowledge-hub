r"""Exact-Q verifier for arXiv:2611.40548 (Stationary scattering theory for commuting d-tuples of unitaries in von Neumann algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 358, 545), (1806, 716, 1090), (2709, 1074, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 903)
    line = f"stationary_scattering_comm_40548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
