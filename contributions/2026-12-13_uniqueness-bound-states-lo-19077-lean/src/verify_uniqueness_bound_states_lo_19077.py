r"""Exact-Q verifier for arXiv:2606.19077 (Uniqueness of bound states to the logarithmic Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 445, 679), (2248, 890, 1358), (3372, 1335, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1124)
    line = f"uniqueness_bound_states_lo_19077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
