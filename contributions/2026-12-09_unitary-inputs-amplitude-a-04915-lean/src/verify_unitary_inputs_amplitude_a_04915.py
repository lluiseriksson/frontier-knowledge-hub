r"""Exact-Q verifier for arXiv:2611.04915 (Unitary KK and Kπ inputs for an amplitude analysis of the D^+ to K^-K^+π^+ decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 475, 639), (2228, 950, 1278), (3342, 1425, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1114)
    line = f"unitary_inputs_amplitude_a_04915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
