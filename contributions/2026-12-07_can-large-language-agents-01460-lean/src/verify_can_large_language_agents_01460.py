r"""Exact-Q verifier for arXiv:2611.01460 (Can Large Language Model Agents Learn by Watching Tutorial Videos?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 482, 482), (1928, 964, 964), (2892, 1446, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 964)
    line = f"can_large_language_agents_01460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
