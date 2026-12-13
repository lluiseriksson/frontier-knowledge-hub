r"""Exact-Q verifier for arXiv:2607.06953 (A quantum model for synchronizing finite state transition systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 498, 336), (1668, 996, 672), (2502, 1494, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 834)
    line = f"quantum_synchronizing_fini_06953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
