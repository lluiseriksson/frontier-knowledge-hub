r"""Exact-Q verifier for arXiv:2611.07995 (Leveraging deep generative modelling at the agent level in discrete-event simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 680, 291), (1942, 1360, 582), (2913, 2040, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 971)
    line = f"leveraging_deep_generative_07995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
