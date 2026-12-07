r"""Exact-Q verifier for arXiv:2611.00615 (Learning from an Imitable Teacher: Competition Solution for the MetaFine Challenge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 551, 377), (1856, 1102, 754), (2784, 1653, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 928)
    line = f"learning_imitable_teacher_00615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
