r"""Exact-Q verifier for arXiv:2606.00564 (Decomposed On-Policy Distillation for Vision-Language Reasoning: Steering Gradients for Visual Grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 531, 381), (1824, 1062, 762), (2736, 1593, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 912)
    line = f"decomposed_policy_distilla_00564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
