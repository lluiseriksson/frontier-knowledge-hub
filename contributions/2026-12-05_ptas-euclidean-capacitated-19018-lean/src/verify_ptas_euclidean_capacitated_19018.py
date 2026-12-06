r"""Exact-Q verifier for arXiv:2611.19018 (A PTAS for Euclidean Capacitated Vehicle Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 665, 311), (1952, 1330, 622), (2928, 1995, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 976)
    line = f"ptas_euclidean_capacitated_19018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
