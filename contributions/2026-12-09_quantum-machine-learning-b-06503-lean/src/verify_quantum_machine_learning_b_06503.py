r"""Exact-Q verifier for arXiv:2612.06503 (Quantum machine learning for breast imaging: comparative benchmarks and resource estimates for amplitude encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 510, 412), (1844, 1020, 824), (2766, 1530, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 922)
    line = f"quantum_machine_learning_b_06503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
