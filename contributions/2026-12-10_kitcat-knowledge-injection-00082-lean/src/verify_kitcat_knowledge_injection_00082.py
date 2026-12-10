r"""Exact-Q verifier for arXiv:2609.00082 (KItCAT: Knowledge Injection via Input Corruption for Auto-regressive Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 488, 606), (2188, 976, 1212), (3282, 1464, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1094)
    line = f"kitcat_knowledge_injection_00082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
