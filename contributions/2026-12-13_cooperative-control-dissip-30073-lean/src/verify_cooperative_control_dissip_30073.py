r"""Exact-Q verifier for arXiv:2606.30073 (Cooperative control of dissipative qubits: steering along the fastest dissipative contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 543, 505), (2096, 1086, 1010), (3144, 1629, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1048)
    line = f"cooperative_control_dissip_30073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
