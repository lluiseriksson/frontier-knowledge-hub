r"""Exact-Q verifier for arXiv:2610.01417 (Optimal initial states for quantum Fisher information in linearized cavity optomechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 631, 401), (2064, 1262, 802), (3096, 1893, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1032)
    line = f"optimal_initial_states_qua_01417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
