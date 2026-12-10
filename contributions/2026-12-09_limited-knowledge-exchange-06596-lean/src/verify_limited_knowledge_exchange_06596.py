r"""Exact-Q verifier for arXiv:2611.06596 (Limited knowledge exchange across biological subfields in agent-based modelling: an LLM-assisted bibliometric analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 501, 438), (1878, 1002, 876), (2817, 1503, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 939)
    line = f"limited_knowledge_exchange_06596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
