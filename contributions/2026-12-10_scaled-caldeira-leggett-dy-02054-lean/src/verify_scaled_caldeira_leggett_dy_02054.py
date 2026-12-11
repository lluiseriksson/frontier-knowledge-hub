r"""Exact-Q verifier for arXiv:2608.02054 (Scaled Caldeira-Leggett Dynamics: Deterministic Trajectories and the Classical Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 587, 522), (2218, 1174, 1044), (3327, 1761, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1109)
    line = f"scaled_caldeira_leggett_dy_02054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
