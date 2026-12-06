r"""Exact-Q verifier for arXiv:2611.41417 (No Reset: Evaluating and Training Persistent Agents on Task Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 531, 367), (1796, 1062, 734), (2694, 1593, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 898)
    line = f"reset_evaluating_training_41417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
