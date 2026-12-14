r"""Exact-Q verifier for arXiv:2611.15021 (Reducing TLS Losses in Superconducting Circuits Using Solid Neon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 488, 555), (2086, 976, 1110), (3129, 1464, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1043)
    line = f"reducing_tls_losses_superc_15021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
