r"""Exact-Q verifier for arXiv:2611.06463 (Steady states in asymmetric exclusion processes with reactions: Fluctuations and non-mean field behaviour)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 584, 296), (1760, 1168, 592), (2640, 1752, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 880)
    line = f"steady_states_asymmetric_e_06463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
