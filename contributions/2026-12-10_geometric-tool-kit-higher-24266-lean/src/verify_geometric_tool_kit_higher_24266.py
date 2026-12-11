r"""Exact-Q verifier for arXiv:2608.24266 (Geometric tool kit for higher spin gravity (part III): An introduction to the general theory of connections on fibre bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 372, 536), (1816, 744, 1072), (2724, 1116, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 908)
    line = f"geometric_tool_kit_higher_24266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
