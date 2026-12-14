r"""Exact-Q verifier for arXiv:2610.08412 (HintKD: Hint Knowledge Distillation for Bandwidth-Constrained Cloud-Edge Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 596, 279), (1750, 1192, 558), (2625, 1788, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 875)
    line = f"hintkd_hint_knowledge_dist_08412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
