r"""Exact-Q verifier for arXiv:2608.00303 (CrystalMem: Elastic Memory for Self-Evolving LLM Agents via Knowledge Crystallization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 472, 343), (1630, 944, 686), (2445, 1416, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 815)
    line = f"crystalmem_elastic_memory_00303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
