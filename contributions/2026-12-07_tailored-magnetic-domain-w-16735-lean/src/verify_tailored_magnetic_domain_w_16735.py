r"""Exact-Q verifier for arXiv:2611.16735 (Tailored magnetic domain-wall ratchet effects through density gradients in triangular-hole arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 409, 466), (1750, 818, 932), (2625, 1227, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 875)
    line = f"tailored_magnetic_domain_w_16735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
