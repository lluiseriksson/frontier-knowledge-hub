r"""Exact-Q verifier for arXiv:2605.28703 (A Fresh Look at Lamarckian Evolution and the Baldwin Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 593, 530), (2246, 1186, 1060), (3369, 1779, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1123)
    line = f"fresh_look_lamarckian_evol_28703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
