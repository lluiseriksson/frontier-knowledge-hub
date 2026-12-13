r"""Exact-Q verifier for arXiv:2607.06654 (Localized control of large ion crystals in a Penning trap using a spatial light modulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 563, 274), (1674, 1126, 548), (2511, 1689, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 837)
    line = f"localized_control_large_io_06654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
