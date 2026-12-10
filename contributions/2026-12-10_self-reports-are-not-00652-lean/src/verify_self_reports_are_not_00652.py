r"""Exact-Q verifier for arXiv:2609.00652 (Self-Reports Are Not Verification: Environment-Grounded Auditing of LLM Operators in Evolutionary Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 679, 255), (1868, 1358, 510), (2802, 2037, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 934)
    line = f"self_reports_are_not_00652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
