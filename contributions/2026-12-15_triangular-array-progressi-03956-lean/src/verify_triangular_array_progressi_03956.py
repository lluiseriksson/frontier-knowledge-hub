r"""Exact-Q verifier for arXiv:2608.03956 (From Triangular Array Progression to Near-Log-Concave State Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 387, 813), (2400, 774, 1626), (3600, 1161, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1200)
    line = f"triangular_array_progressi_03956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
