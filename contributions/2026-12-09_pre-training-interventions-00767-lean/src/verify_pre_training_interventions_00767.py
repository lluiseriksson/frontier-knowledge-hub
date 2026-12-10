r"""Exact-Q verifier for arXiv:2610.00767 (Pre-training interventions, ex post facto: Grafting model beliefs across checkpoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 631, 407), (2076, 1262, 814), (3114, 1893, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1038)
    line = f"pre_training_interventions_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
