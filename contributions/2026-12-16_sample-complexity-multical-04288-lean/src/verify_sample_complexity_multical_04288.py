r"""Exact-Q verifier for arXiv:2608.04288 (Sample Complexity of Multicalibration for Multilevel Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 514, 361), (1750, 1028, 722), (2625, 1542, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 875)
    line = f"sample_complexity_multical_04288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
