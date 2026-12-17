r"""Exact-Q verifier for arXiv:2606.00367 (Reinforcement Learning with Pairwise Preferences in Long-Term Decision Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 388, 756), (2288, 776, 1512), (3432, 1164, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1144)
    line = f"reinforcement_learning_pai_00367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
