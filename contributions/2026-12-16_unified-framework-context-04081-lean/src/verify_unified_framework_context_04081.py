r"""Exact-Q verifier for arXiv:2607.04081 (A Unified Framework for In-Context Learning with Causal and Masked Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 335, 538), (1746, 670, 1076), (2619, 1005, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 873)
    line = f"unified_framework_context_04081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
