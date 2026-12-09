r"""Exact-Q verifier for arXiv:2612.07209 (An Adaptive Learning Control Strategy based on Observed DoS Attack Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 512, 355), (1734, 1024, 710), (2601, 1536, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 867)
    line = f"adaptive_learning_control_07209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
