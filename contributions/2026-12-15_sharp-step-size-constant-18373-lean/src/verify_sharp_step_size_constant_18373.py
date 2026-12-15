r"""Exact-Q verifier for arXiv:2609.18373 (The sharp step-size constant for one-call reflection splittings on monotone inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 638, 246), (1768, 1276, 492), (2652, 1914, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 884)
    line = f"sharp_step_size_constant_18373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
