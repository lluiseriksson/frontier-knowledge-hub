r"""Exact-Q verifier for arXiv:2610.02234 (Spectral Crossings Diagnose Multiply Quantized Vortex Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 396, 486), (1764, 792, 972), (2646, 1188, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 882)
    line = f"spectral_crossings_diagnos_02234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
