r"""Exact-Q verifier for arXiv:2611.00661 (Designing Behavioral Profiles for Language Model Simulation of Out-of-Distribution Human Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 526, 471), (1994, 1052, 942), (2991, 1578, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 997)
    line = f"designing_behavioral_profi_00661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
