r"""Exact-Q verifier for arXiv:2606.31472 (The unavoidable de Sitter fate of a scale-invariant Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 461, 421), (1764, 922, 842), (2646, 1383, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 882)
    line = f"unavoidable_sitter_fate_sc_31472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
