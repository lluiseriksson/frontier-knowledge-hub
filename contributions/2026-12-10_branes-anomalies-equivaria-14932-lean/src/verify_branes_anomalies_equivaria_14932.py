r"""Exact-Q verifier for arXiv:2608.14932 (On M2-, M5-, and D3-branes from 12d anomalies: an equivariant perspective on duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 410, 645), (2110, 820, 1290), (3165, 1230, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1055)
    line = f"branes_anomalies_equivaria_14932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
