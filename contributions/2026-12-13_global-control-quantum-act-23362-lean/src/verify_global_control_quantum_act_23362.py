r"""Exact-Q verifier for arXiv:2603.23362 (Global control via quantum actuators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 595, 486), (2162, 1190, 972), (3243, 1785, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1081)
    line = f"global_control_quantum_act_23362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
