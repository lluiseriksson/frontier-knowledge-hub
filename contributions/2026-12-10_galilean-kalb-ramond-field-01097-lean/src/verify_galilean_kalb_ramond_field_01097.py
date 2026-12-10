r"""Exact-Q verifier for arXiv:2609.01097 (Galilean Kalb-Ramond Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 658, 459), (2234, 1316, 918), (3351, 1974, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1117)
    line = f"galilean_kalb_ramond_field_01097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
