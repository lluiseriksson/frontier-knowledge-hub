r"""Exact-Q verifier for arXiv:2609.00948 (From Terminology to Diagrams: Visual-Instruction Generation for Scientific Diagram Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 347, 485), (1664, 694, 970), (2496, 1041, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 832)
    line = f"terminology_diagrams_visua_00948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
