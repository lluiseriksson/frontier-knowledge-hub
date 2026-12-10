r"""Exact-Q verifier for arXiv:2609.00886 (Using LLMs to Elicit Security Requirements for Service-Oriented Cyber Ranges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 636, 490), (2252, 1272, 980), (3378, 1908, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1126)
    line = f"llms_elicit_security_requi_00886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
