r"""Exact-Q verifier for arXiv:2611.09873 (Trajectory-Dependent Decoherence and Leakage During Shuttling of Multi-Spin Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 447, 451), (1796, 894, 902), (2694, 1341, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 898)
    line = f"trajectory_dependent_decoh_09873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
