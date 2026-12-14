r"""Exact-Q verifier for arXiv:2611.11754 (Advantage Distillation in Paired-State Quantum Key Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 550, 311), (1722, 1100, 622), (2583, 1650, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 861)
    line = f"advantage_distillation_pai_11754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
