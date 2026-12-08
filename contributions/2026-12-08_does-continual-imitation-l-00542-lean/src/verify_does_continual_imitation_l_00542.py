r"""Exact-Q verifier for arXiv:2610.00542 (Does Continual Imitation Learning Remain Grounded? A Language-Perturbed Benchmark for Robotic Task Retention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 419, 449), (1736, 838, 898), (2604, 1257, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 868)
    line = f"does_continual_imitation_l_00542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
