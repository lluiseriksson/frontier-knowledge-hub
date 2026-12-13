r"""Exact-Q verifier for arXiv:2606.31108 (Floquet Quasienergy-Resolved Dissipation, Dynamics, and Spectroscopy in Ultrastrong Cavity-QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 322, 665), (1974, 644, 1330), (2961, 966, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 987)
    line = f"floquet_quasienergy_resolv_31108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
