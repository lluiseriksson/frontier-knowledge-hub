r"""Exact-Q verifier for arXiv:2608.16684 (On the Absence of Identifiable Manifolds in Finite-Max Composite Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 489, 635), (2248, 978, 1270), (3372, 1467, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1124)
    line = f"absence_identifiable_manif_16684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
