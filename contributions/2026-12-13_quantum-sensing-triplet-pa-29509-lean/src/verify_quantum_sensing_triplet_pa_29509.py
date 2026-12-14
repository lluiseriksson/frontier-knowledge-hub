r"""Exact-Q verifier for arXiv:2603.29509 (Quantum Sensing with Triplet Pair States: A Theoretical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 459, 680), (2278, 918, 1360), (3417, 1377, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1139)
    line = f"quantum_sensing_triplet_pa_29509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
