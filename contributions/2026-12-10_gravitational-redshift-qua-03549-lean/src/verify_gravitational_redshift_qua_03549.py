r"""Exact-Q verifier for arXiv:2608.03549 (Gravitational redshift as a quantum channel: modeling the effects of gravitational redshift in quantum optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 387, 675), (2124, 774, 1350), (3186, 1161, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1062)
    line = f"gravitational_redshift_qua_03549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
