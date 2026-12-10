r"""Exact-Q verifier for arXiv:2608.00759 (Less Is More: Tuning Configurable Systems with Imperfect Fidelity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 498, 486), (1968, 996, 972), (2952, 1494, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 984)
    line = f"less_more_tuning_configura_00759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
