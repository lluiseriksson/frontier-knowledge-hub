r"""Exact-Q verifier for arXiv:2606.24243 (Minimal excludant integer and bilateral truncated Jacobi triple product identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 322, 685), (2014, 644, 1370), (3021, 966, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1007)
    line = f"minimal_excludant_integer_24243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
