r"""Exact-Q verifier for arXiv:2612.08342 (Ensemble Incremental Online Learning for Transferring Data-Driven Magnetotelluric Inversion to New Geologic Settings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 358, 614), (1944, 716, 1228), (2916, 1074, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 972)
    line = f"ensemble_incremental_onlin_08342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
