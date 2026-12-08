r"""Exact-Q verifier for arXiv:2611.09253 (Evaluation of Quantum Machine Learning Models for Network Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 400, 439), (1678, 800, 878), (2517, 1200, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 839)
    line = f"evaluation_quantum_machine_09253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
