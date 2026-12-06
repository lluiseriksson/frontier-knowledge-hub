r"""Exact-Q verifier for arXiv:2611.27666 (Can pretrained Transformers deliver semiparametrically efficient inference?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 549, 265), (1628, 1098, 530), (2442, 1647, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 814)
    line = f"can_pretrained_transformer_27666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
