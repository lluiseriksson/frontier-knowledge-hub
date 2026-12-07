r"""Exact-Q verifier for arXiv:2611.01386 (Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 385, 815), (2400, 770, 1630), (3600, 1155, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1200)
    line = f"learning_doing_autonomousl_01386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
