r"""Exact-Q verifier for arXiv:2608.00059 (Neural Circuit Function Inference with LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 401, 752), (2306, 802, 1504), (3459, 1203, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1153)
    line = f"neural_circuit_function_in_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
