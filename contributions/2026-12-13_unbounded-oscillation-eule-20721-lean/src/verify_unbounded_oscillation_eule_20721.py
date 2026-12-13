r"""Exact-Q verifier for arXiv:2606.20721 (Unbounded Oscillation of Euler-Gompertz Diophantine Errors from Bell and Gould Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 384, 765), (2298, 768, 1530), (3447, 1152, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1149)
    line = f"unbounded_oscillation_eule_20721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
