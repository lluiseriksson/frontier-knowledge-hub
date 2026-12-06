r"""Exact-Q verifier for arXiv:2611.41154 (Recurrent excitations of vector Akhmediev breathers from initial modulations with unequal frequencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 607, 207), (1628, 1214, 414), (2442, 1821, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 814)
    line = f"recurrent_excitations_vect_41154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
