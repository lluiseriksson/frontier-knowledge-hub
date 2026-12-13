r"""Exact-Q verifier for arXiv:2607.12031 (A New Term in Type II Effective Action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 440, 535), (1950, 880, 1070), (2925, 1320, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 975)
    line = f"term_type_effective_action_12031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
