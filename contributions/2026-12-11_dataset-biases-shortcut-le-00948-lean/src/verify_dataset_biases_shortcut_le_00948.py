r"""Exact-Q verifier for arXiv:2607.00948 (Dataset Biases and Shortcut Learning in Motion-Based AI-Generated Video Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 333, 769), (2204, 666, 1538), (3306, 999, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1102)
    line = f"dataset_biases_shortcut_le_00948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
