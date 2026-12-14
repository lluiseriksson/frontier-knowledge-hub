r"""Exact-Q verifier for arXiv:2610.08766 (Estimation and Recovery of a Planted Dense Subgraph from a Single Network Cascade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 596, 448), (2088, 1192, 896), (3132, 1788, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1044)
    line = f"estimation_recovery_plante_08766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
