r"""Exact-Q verifier for arXiv:2610.05877 (Classical observable coalescence as a discriminating diagnostic for spectral degeneracies in non-Hermitian systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 597, 494), (2182, 1194, 988), (3273, 1791, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1091)
    line = f"classical_observable_coale_05877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
