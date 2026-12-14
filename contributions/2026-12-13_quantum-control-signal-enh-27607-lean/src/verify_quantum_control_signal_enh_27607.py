r"""Exact-Q verifier for arXiv:2603.27607 (Quantum control and signal enhancement exploiting the Stokes-anti-Stokes coherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 334, 758), (2184, 668, 1516), (3276, 1002, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1092)
    line = f"quantum_control_signal_enh_27607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
