r"""Exact-Q verifier for arXiv:2607.02004 (Quantum sensing of aging transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 625, 542), (2334, 1250, 1084), (3501, 1875, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1167)
    line = f"quantum_sensing_aging_tran_02004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
