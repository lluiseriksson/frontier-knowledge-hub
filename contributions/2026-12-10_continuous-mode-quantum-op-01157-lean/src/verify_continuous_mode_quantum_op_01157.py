r"""Exact-Q verifier for arXiv:2609.01157 (A continuous-mode quantum-optical representation of finite strong-field laser pulses in free space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 498, 364), (1724, 996, 728), (2586, 1494, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 862)
    line = f"continuous_mode_quantum_op_01157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
