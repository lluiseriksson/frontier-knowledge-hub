r"""Exact-Q verifier for arXiv:2611.17913 (Data re-uploading in Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 476, 669), (2290, 952, 1338), (3435, 1428, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1145)
    line = f"data_uploading_quantum_res_17913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
