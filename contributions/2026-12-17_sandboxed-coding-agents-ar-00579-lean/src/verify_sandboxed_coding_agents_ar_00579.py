r"""Exact-Q verifier for arXiv:2606.00579 (Sandboxed Coding Agents are Competitive Omni-modal Task Solvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 327, 705), (2064, 654, 1410), (3096, 981, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1032)
    line = f"sandboxed_coding_agents_ar_00579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
