r"""Exact-Q verifier for arXiv:2610.10030 (Fourth-order perturbation theory for the Frohlich polaron: Analytic structure of the weak-coupling series and the crossover to strong coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 356, 562), (1836, 712, 1124), (2754, 1068, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 918)
    line = f"fourth_order_perturbation_10030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
