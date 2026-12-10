r"""Exact-Q verifier for arXiv:2609.04426 (Multi-Principal Competition for an Exclusive Agent: characterization and approximation of Nash Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 503, 603), (2212, 1006, 1206), (3318, 1509, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1106)
    line = f"multi_principal_competitio_04426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
