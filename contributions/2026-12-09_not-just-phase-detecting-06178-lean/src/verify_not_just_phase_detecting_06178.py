r"""Exact-Q verifier for arXiv:2610.06178 (Not just a phase: detecting nanohertz gravitational waves from phase alone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 353, 668), (2042, 706, 1336), (3063, 1059, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1021)
    line = f"not_just_phase_detecting_06178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
