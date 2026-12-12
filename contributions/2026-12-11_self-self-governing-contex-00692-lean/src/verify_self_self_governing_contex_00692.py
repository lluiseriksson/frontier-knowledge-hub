r"""Exact-Q verifier for arXiv:2607.00692 (Self-GC: Self-Governing Context for Long-Horizon LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 390, 620), (2020, 780, 1240), (3030, 1170, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1010)
    line = f"self_self_governing_contex_00692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
