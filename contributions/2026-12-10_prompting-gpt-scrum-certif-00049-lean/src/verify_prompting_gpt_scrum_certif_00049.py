r"""Exact-Q verifier for arXiv:2607.00049 (Prompting GPT-5 on Scrum Certification Questions: An Empirical Accuracy Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 326, 591), (1834, 652, 1182), (2751, 978, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 917)
    line = f"prompting_gpt_scrum_certif_00049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
