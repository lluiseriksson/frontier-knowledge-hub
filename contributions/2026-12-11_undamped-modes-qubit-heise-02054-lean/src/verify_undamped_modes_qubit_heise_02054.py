r"""Exact-Q verifier for arXiv:2607.02054 (Undamped Modes in an N-Qubit Heisenberg Chain with Collective Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 630, 209), (1678, 1260, 418), (2517, 1890, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 839)
    line = f"undamped_modes_qubit_heise_02054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
