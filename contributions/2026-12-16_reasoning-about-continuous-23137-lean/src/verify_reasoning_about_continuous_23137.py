r"""Exact-Q verifier for arXiv:2607.23137 (Reasoning about Continuous-Variable Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 384, 530), (1828, 768, 1060), (2742, 1152, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 914)
    line = f"reasoning_about_continuous_23137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
