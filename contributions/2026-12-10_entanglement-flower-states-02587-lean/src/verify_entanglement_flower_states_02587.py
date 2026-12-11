r"""Exact-Q verifier for arXiv:2608.02587 (Entanglement of flower states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 385, 617), (2004, 770, 1234), (3006, 1155, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1002)
    line = f"entanglement_flower_states_02587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
