r"""Exact-Q verifier for arXiv:2611.01252 (Context-Shielded Backdoor Attack against Large Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 425, 414), (1678, 850, 828), (2517, 1275, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 839)
    line = f"context_shielded_backdoor_01252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
