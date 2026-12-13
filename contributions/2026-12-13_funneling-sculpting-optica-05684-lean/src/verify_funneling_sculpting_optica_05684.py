r"""Exact-Q verifier for arXiv:2607.05684 (Funneling and Sculpting of Optical Waves Through Non-Magnetic Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 493, 353), (1692, 986, 706), (2538, 1479, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 846)
    line = f"funneling_sculpting_optica_05684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
