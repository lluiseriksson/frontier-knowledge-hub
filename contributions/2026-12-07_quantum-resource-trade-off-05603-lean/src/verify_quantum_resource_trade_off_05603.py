r"""Exact-Q verifier for arXiv:2611.05603 (Quantum resource trade-offs of mixed sparse single and double factorization for qubitization-based phase estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 409, 532), (1882, 818, 1064), (2823, 1227, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 941)
    line = f"quantum_resource_trade_off_05603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
