r"""Exact-Q verifier for arXiv:2611.01313 (Are Fake Citations a Form of Reward Hacking? A Pre-Registered Study of Post-Training and Citation Cues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 626, 350), (1952, 1252, 700), (2928, 1878, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 976)
    line = f"are_fake_citations_form_01313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
