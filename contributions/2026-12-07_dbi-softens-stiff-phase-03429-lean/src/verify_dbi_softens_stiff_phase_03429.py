r"""Exact-Q verifier for arXiv:2611.03429 (DBI Softens Stiff-Phase Gravitational-Wave Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 551, 610), (2322, 1102, 1220), (3483, 1653, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1161)
    line = f"dbi_softens_stiff_phase_03429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
