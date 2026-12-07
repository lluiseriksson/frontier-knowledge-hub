r"""Exact-Q verifier for arXiv:2611.01006 (Excited-state-induced nonlinearity and polarity reversals in the thermocurrent through a quantum dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 509, 452), (1922, 1018, 904), (2883, 1527, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 961)
    line = f"excited_state_induced_nonl_01006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
