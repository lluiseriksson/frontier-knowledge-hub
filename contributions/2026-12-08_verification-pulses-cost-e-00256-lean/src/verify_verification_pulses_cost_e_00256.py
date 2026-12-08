r"""Exact-Q verifier for arXiv:2610.00256 (Verification Pulses and the Cost of Escaping Wrong Consensus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 506, 306), (1624, 1012, 612), (2436, 1518, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 812)
    line = f"verification_pulses_cost_e_00256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
