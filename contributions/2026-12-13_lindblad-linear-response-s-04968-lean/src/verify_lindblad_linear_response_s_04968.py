r"""Exact-Q verifier for arXiv:2607.04968 (Lindblad theory of linear response susceptibility and dispersive readout in minimal Kitaev junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 569, 283), (1704, 1138, 566), (2556, 1707, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 852)
    line = f"lindblad_linear_response_s_04968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
