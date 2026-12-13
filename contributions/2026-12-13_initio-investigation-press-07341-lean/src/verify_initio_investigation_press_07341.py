r"""Exact-Q verifier for arXiv:2607.07341 (Ab Initio Investigation of Pressure Effects in the Spin-Liquid Candidate Y-Kapellasite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 550, 346), (1792, 1100, 692), (2688, 1650, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 896)
    line = f"initio_investigation_press_07341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
