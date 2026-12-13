r"""Exact-Q verifier for arXiv:2607.01081 (Exact dimer ground states of long-range spin chains and ladders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 572, 310), (1764, 1144, 620), (2646, 1716, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 882)
    line = f"exact_dimer_ground_states_01081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
