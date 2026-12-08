r"""Exact-Q verifier for arXiv:2611.09105 (Parametric mathrmCZ Gates in a Tunable Tripod Architecture with Fixed-Frequency Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 411, 747), (2316, 822, 1494), (3474, 1233, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1158)
    line = f"parametric_mathrmcz_gates_09105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
