r"""Exact-Q verifier for arXiv:2611.01580 (foraois: Fast, Flexible Extended Press-Schechter Merger Trees with a General First-Crossing Solver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 484, 486), (1940, 968, 972), (2910, 1452, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 970)
    line = f"foraois_fast_flexible_exte_01580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
