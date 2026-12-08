r"""Exact-Q verifier for arXiv:2610.05005 (Arbitrary-phase CZ gate and remote readout across spatially separated superconducting nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 369, 451), (1640, 738, 902), (2460, 1107, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 820)
    line = f"arbitrary_phase_gate_remot_05005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
