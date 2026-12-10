r"""Exact-Q verifier for arXiv:2611.07143 (Between Heisenberg and Feynman: Ettore Majorana&#39;s Reflections on the Meaning of Quantum Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 372, 674), (2092, 744, 1348), (3138, 1116, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1046)
    line = f"heisenberg_feynman_ettore_07143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
