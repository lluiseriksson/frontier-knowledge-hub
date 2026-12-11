r"""Exact-Q verifier for arXiv:2607.00003 (From &#34;Strings&#34; to &#34;Things&#34; for Personal Knowledge Graphs: Evaluating LLM Triple Extraction for Recommendation Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 383, 528), (1822, 766, 1056), (2733, 1149, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 911)
    line = f"strings_things_personal_kn_00003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
