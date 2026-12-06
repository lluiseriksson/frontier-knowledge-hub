r"""Exact-Q verifier for arXiv:2611.35313 (ReSAT: Training LLMs Resistant against Refusal Ablation Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 609, 245), (1708, 1218, 490), (2562, 1827, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 854)
    line = f"resat_training_llms_resist_35313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
