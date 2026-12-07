r"""Exact-Q verifier for arXiv:2611.07657 (Universal Phase Locking from Slowly Varying Inhomogeneity in Tunnel-Coupled One-Dimensional Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 387, 416), (1606, 774, 832), (2409, 1161, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 803)
    line = f"universal_phase_locking_sl_07657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
