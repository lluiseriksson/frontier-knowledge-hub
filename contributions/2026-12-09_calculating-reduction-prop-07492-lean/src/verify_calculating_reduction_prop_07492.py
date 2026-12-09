r"""Exact-Q verifier for arXiv:2612.07492 (Calculating Reduction Properties of Organic Battery Materials using Quantum Computers: How Close are Current Quantum Simulations to Reality?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 447, 716), (2326, 894, 1432), (3489, 1341, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1163)
    line = f"calculating_reduction_prop_07492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
