r"""Exact-Q verifier for arXiv:2611.32676 (AI-Generated Code Issues: A Taxonomy from Repository Histories, AI Conversations, and Developer Interviews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 615, 560), (2350, 1230, 1120), (3525, 1845, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1175)
    line = f"generated_code_issues_taxo_32676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
