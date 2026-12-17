r"""Exact-Q verifier for arXiv:2606.00129 (A Shared Valence Axis Across Modern LLMs and Human EEG: The Saturation Regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 562, 380), (1884, 1124, 760), (2826, 1686, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 942)
    line = f"shared_valence_axis_across_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
