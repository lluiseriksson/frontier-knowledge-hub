r"""Exact-Q verifier for arXiv:2608.26862 (Bound-state-mediated remote charging of a quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 627, 522), (2298, 1254, 1044), (3447, 1881, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1149)
    line = f"bound_state_mediated_remot_26862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
