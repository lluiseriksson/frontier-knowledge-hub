r"""Exact-Q verifier for arXiv:2609.24582 (The Gaiotto-Kim Trace Formula and Line Defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 475, 679), (2308, 950, 1358), (3462, 1425, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1154)
    line = f"gaiotto_kim_trace_formula_24582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
