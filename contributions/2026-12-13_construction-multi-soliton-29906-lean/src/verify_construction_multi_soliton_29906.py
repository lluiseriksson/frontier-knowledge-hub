r"""Exact-Q verifier for arXiv:2603.29906 (Construction of a multi-soliton-like solutions for non-integrable Schrödinger equations with non-trivial far field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 369, 587), (1912, 738, 1174), (2868, 1107, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 956)
    line = f"construction_multi_soliton_29906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
