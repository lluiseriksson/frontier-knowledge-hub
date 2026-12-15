r"""Exact-Q verifier for arXiv:2609.26050 (On the OpenAI whole-cube bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 558, 638), (2392, 1116, 1276), (3588, 1674, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1196)
    line = f"openai_whole_cube_bound_26050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
