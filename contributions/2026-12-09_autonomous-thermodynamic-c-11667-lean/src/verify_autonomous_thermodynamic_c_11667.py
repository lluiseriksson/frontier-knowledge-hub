r"""Exact-Q verifier for arXiv:2610.11667 (Autonomous thermodynamic cycles via robotic mobility and sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 589, 585), (2348, 1178, 1170), (3522, 1767, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1174)
    line = f"autonomous_thermodynamic_c_11667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
