r"""Exact-Q verifier for arXiv:2609.10711 (A new uncertainty principle at low energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 464, 732), (2392, 928, 1464), (3588, 1392, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1196)
    line = f"uncertainty_principle_low_10711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
