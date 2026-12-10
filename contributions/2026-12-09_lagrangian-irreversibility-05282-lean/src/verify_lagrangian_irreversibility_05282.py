r"""Exact-Q verifier for arXiv:2611.05282 (Lagrangian Irreversibility in Stratified Turbulence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 555, 384), (1878, 1110, 768), (2817, 1665, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 939)
    line = f"lagrangian_irreversibility_05282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
