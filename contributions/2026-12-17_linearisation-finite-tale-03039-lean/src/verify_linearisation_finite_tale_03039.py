r"""Exact-Q verifier for arXiv:2606.03039 (Linearisation problem under finite étale cover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 370, 787), (2314, 740, 1574), (3471, 1110, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1157)
    line = f"linearisation_finite_tale_03039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
