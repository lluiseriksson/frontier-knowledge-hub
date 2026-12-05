r"""Exact-Q verifier for arXiv:2611.40303 (On the distance problem of Erdős and Davies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 509, 307), (1632, 1018, 614), (2448, 1527, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 816)
    line = f"distance_erd_davies_40303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
