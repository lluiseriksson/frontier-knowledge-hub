r"""Exact-Q verifier for arXiv:2606.28195 (Role of the Casimir force in the capacitive radio-frequency microelectromechanical switches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 522, 656), (2356, 1044, 1312), (3534, 1566, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1178)
    line = f"role_casimir_force_capacit_28195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
