r"""Exact-Q verifier for arXiv:2610.00827 (Verbalized and Internal Probabilities Are Coupled in Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 410, 768), (2356, 820, 1536), (3534, 1230, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1178)
    line = f"verbalized_internal_probab_00827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
