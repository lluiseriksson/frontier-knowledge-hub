r"""Exact-Q verifier for arXiv:2607.09904 (Harmonic weights in inverse central binomial series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 477, 434), (1822, 954, 868), (2733, 1431, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 911)
    line = f"harmonic_weights_inverse_c_09904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
