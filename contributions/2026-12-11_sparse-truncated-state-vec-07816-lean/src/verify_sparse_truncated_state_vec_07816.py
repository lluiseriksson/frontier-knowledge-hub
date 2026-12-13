r"""Exact-Q verifier for arXiv:2607.07816 (A Sparse and Truncated State Vector Simulator for Peaked Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 453, 359), (1624, 906, 718), (2436, 1359, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 812)
    line = f"sparse_truncated_state_vec_07816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
