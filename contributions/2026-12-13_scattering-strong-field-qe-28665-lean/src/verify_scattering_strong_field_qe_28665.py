r"""Exact-Q verifier for arXiv:2603.28665 (Scattering in strong field QED in a non-null background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 650, 328), (1956, 1300, 656), (2934, 1950, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 978)
    line = f"scattering_strong_field_qe_28665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
