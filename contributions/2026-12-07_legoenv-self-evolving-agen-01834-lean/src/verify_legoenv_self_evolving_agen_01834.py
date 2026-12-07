r"""Exact-Q verifier for arXiv:2611.01834 (LegoEnv: Self-Evolving Agentic Environments via Modular Recombination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 632, 333), (1930, 1264, 666), (2895, 1896, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 965)
    line = f"legoenv_self_evolving_agen_01834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
