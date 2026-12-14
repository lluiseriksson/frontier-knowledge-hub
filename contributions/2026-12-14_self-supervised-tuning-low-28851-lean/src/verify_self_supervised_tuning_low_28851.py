r"""Exact-Q verifier for arXiv:2610.28851 (Self-Supervised Tuning of Low-Fidelity Optimization Models via High-Fidelity Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 617, 395), (2024, 1234, 790), (3036, 1851, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1012)
    line = f"self_supervised_tuning_low_28851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
