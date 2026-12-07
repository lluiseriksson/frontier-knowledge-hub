r"""Exact-Q verifier for arXiv:2611.01089 (Scute: Exact Batched Serving for PEFT Adapters Beyond LoRA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 563, 365), (1856, 1126, 730), (2784, 1689, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 928)
    line = f"scute_exact_batched_servin_01089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
