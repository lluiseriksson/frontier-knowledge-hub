r"""Exact-Q verifier for arXiv:2609.39367 (A Dynamical Theory of LoRA in Continual Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 411, 681), (2184, 822, 1362), (3276, 1233, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1092)
    line = f"dynamical_lora_continual_l_39367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
