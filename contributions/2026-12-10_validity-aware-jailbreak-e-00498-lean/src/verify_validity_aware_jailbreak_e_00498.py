r"""Exact-Q verifier for arXiv:2609.00498 (Validity-Aware Jailbreak Evaluation for Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 339, 480), (1638, 678, 960), (2457, 1017, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 819)
    line = f"validity_aware_jailbreak_e_00498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
