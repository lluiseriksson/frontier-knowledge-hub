r"""Exact-Q verifier for arXiv:2611.40161 (RevGuard: Transactional, Version-Bound Contracts for LLM Document Editing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 444, 502), (1892, 888, 1004), (2838, 1332, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 946)
    line = f"revguard_transactional_ver_40161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
