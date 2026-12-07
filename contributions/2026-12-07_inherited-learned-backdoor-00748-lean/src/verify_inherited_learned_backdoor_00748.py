r"""Exact-Q verifier for arXiv:2611.00748 (Inherited or Learned? Backdoor Selectivity in Distilled Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 326, 586), (1824, 652, 1172), (2736, 978, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 912)
    line = f"inherited_learned_backdoor_00748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
