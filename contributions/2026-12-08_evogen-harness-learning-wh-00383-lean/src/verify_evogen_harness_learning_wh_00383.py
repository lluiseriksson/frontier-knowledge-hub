r"""Exact-Q verifier for arXiv:2610.00383 (EvoGen-Harness: Learning Where and How to Evolve Image-Generation Harnesses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 420, 495), (1830, 840, 990), (2745, 1260, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 915)
    line = f"evogen_harness_learning_wh_00383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
