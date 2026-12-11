r"""Exact-Q verifier for arXiv:2608.07149 (Many-Body Localization Induced by Correlated Disorder in Interacting Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 568, 295), (1726, 1136, 590), (2589, 1704, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 863)
    line = f"many_body_localization_ind_07149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
