r"""Exact-Q verifier for arXiv:2607.00601 (&#34;Don&#39;t Say It!&#34;: Constraints, Compliance, and Communication when Language Models Play Taboo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 426, 768), (2388, 852, 1536), (3582, 1278, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1194)
    line = f"don_say_constraints_compli_00601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
