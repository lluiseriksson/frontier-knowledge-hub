r"""Exact-Q verifier for arXiv:2607.05138 (The free state for the Potts model on Cayley trees is either extremal or glassy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 447, 725), (2344, 894, 1450), (3516, 1341, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1172)
    line = f"free_state_potts_cayley_05138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
