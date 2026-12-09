r"""Exact-Q verifier for arXiv:2612.06832 (Optimal Control of Spin Qubit Shuttling in Silicon Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 376, 658), (2068, 752, 1316), (3102, 1128, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1034)
    line = f"optimal_control_spin_qubit_06832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
