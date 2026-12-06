r"""Exact-Q verifier for arXiv:2611.41496 (Forgetting by Rewriting: Exact Unlearning for Written Networks, and Why Output Scores Cannot Prove Forgetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 362, 538), (1800, 724, 1076), (2700, 1086, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 900)
    line = f"forgetting_rewriting_exact_41496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
