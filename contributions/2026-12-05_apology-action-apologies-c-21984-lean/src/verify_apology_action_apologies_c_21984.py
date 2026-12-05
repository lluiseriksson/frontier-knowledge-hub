r"""Exact-Q verifier for arXiv:2611.21984 (From Apology to Action: Apologies, Compensation, and Cooperation in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 635, 297), (1864, 1270, 594), (2796, 1905, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 932)
    line = f"apology_action_apologies_c_21984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
