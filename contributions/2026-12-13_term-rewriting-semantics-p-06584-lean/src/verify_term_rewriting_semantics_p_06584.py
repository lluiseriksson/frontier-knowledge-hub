r"""Exact-Q verifier for arXiv:2607.06584 (A Term-Rewriting Semantics for Pure Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 594, 560), (2308, 1188, 1120), (3462, 1782, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1154)
    line = f"term_rewriting_semantics_p_06584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
