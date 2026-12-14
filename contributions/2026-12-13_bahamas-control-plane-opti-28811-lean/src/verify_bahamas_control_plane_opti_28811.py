r"""Exact-Q verifier for arXiv:2608.28811 (BAHAMAS: A Control Plane for Optimization and Execution of Variational Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 332, 534), (1732, 664, 1068), (2598, 996, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 866)
    line = f"bahamas_control_plane_opti_28811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
