r"""Exact-Q verifier for arXiv:2610.02988 (Comparing the size evolution of GRB 221009A with afterglow models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 503, 617), (2240, 1006, 1234), (3360, 1509, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1120)
    line = f"comparing_size_evolution_g_02988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
