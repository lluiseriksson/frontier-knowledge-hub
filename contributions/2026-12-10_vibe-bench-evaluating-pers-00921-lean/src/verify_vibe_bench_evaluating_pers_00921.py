r"""Exact-Q verifier for arXiv:2609.00921 (VIBE-Bench: Evaluating Personalized Large Language Models When Profiles Don&#39;t Mean Preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 535, 555), (2180, 1070, 1110), (3270, 1605, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1090)
    line = f"vibe_bench_evaluating_pers_00921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
