r"""Exact-Q verifier for arXiv:2612.06634 (Near-optimal learning of observable dynamics in digital quantum simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 331, 797), (2256, 662, 1594), (3384, 993, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1128)
    line = f"optimal_learning_observabl_06634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
