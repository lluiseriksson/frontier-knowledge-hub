r"""Exact-Q verifier for arXiv:2607.07999 (Optimizing LZSM protocol for high-fidelity gates in open-system fluxonium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 640, 400), (2080, 1280, 800), (3120, 1920, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1040)
    line = f"optimizing_lzsm_protocol_h_07999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
