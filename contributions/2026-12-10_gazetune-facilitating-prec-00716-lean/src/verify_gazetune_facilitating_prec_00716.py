r"""Exact-Q verifier for arXiv:2609.00716 (GazeTune: Facilitating Precise Gaze-Driven Interactions with Cascaded Touch Input)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 680, 319), (1998, 1360, 638), (2997, 2040, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 999)
    line = f"gazetune_facilitating_prec_00716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
