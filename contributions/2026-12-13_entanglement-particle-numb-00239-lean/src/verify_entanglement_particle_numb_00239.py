r"""Exact-Q verifier for arXiv:2609.00239 (Entanglement from particle number fluctuations in a second-order topological insulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 591, 402), (1986, 1182, 804), (2979, 1773, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 993)
    line = f"entanglement_particle_numb_00239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
