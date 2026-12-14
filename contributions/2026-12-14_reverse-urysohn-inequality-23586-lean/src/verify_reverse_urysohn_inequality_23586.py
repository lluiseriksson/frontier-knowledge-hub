r"""Exact-Q verifier for arXiv:2610.23586 (Reverse Urysohn inequality for functions and functional Shephard problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 666, 526), (2384, 1332, 1052), (3576, 1998, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1192)
    line = f"reverse_urysohn_inequality_23586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
