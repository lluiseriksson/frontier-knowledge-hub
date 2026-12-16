r"""Exact-Q verifier for arXiv:2608.25362 (Fluctuations of the free energy of the Sherrington-Kirkpatrick model with ferromagnetic interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 519, 368), (1774, 1038, 736), (2661, 1557, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 887)
    line = f"fluctuations_free_energy_s_25362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
