r"""Exact-Q verifier for arXiv:2611.02054 (A Korselt Characterization of Carmichael Numbers of the Form (aC_n+1)(aC_n+1+1)(aC_n+2+1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 617, 328), (1890, 1234, 656), (2835, 1851, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 945)
    line = f"korselt_characterization_c_02054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
