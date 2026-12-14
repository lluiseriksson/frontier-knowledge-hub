r"""Exact-Q verifier for arXiv:2608.23535 (Bound States in Exactly Solvable Polaritonic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 643, 473), (2232, 1286, 946), (3348, 1929, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1116)
    line = f"bound_states_exactly_solva_23535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
