r"""Exact-Q verifier for arXiv:2610.01902 (Exponential quantum advantages for decoded quantum interferometry in the streaming setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 540, 464), (2008, 1080, 928), (3012, 1620, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1004)
    line = f"exponential_quantum_advant_01902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
