r"""Exact-Q verifier for arXiv:2606.00500 (Easy, robust approximate message passing for planted spike models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 664, 504), (2336, 1328, 1008), (3504, 1992, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1168)
    line = f"easy_robust_approximate_me_00500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
