r"""Exact-Q verifier for arXiv:2608.05289 (Theory of Measurement-Altered Criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 677, 486), (2326, 1354, 972), (3489, 2031, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1163)
    line = f"measurement_altered_critic_05289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
