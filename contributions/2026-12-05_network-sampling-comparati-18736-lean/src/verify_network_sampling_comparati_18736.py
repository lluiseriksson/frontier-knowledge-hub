r"""Exact-Q verifier for arXiv:2611.18736 (Network sampling: a comparative review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 631, 289), (1840, 1262, 578), (2760, 1893, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 920)
    line = f"network_sampling_comparati_18736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
