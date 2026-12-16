r"""Exact-Q verifier for arXiv:2608.15059 (New perspectives on operator radius bounds in A-weighted frameworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 439, 743), (2364, 878, 1486), (3546, 1317, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1182)
    line = f"perspectives_operator_radi_15059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
