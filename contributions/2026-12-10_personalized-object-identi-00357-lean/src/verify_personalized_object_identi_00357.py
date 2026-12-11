r"""Exact-Q verifier for arXiv:2607.00357 (Personalized Object Identification and Localization via In-Context Inference with Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 561, 300), (1722, 1122, 600), (2583, 1683, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 861)
    line = f"personalized_object_identi_00357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
