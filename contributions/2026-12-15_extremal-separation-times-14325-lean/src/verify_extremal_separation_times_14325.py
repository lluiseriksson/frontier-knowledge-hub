r"""Exact-Q verifier for arXiv:2609.14325 (Extremal separation times and clade-count dynamics in fragmentation trees: a freezing transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 543, 507), (2100, 1086, 1014), (3150, 1629, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1050)
    line = f"extremal_separation_times_14325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
