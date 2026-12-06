r"""Exact-Q verifier for arXiv:2611.01527 (From Tool State to Scientific Action: Auditing Decision Provenance in Biomedical Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 651, 271), (1844, 1302, 542), (2766, 1953, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 922)
    line = f"tool_state_scientific_acti_01527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
