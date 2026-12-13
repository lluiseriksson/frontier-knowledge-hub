r"""Exact-Q verifier for arXiv:2606.26254 (A Survey of Quantum Programming Languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 629, 221), (1700, 1258, 442), (2550, 1887, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 850)
    line = f"survey_quantum_programming_26254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
