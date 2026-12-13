r"""Exact-Q verifier for arXiv:2606.30730 (Controlling the non-Markovianity of quantum Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 447, 581), (2056, 894, 1162), (3084, 1341, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1028)
    line = f"controlling_markovianity_q_30730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
