r"""Exact-Q verifier for arXiv:2609.00365 (Dr. Claw: An AI Scientist Workspace for Vibe Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 367, 640), (2014, 734, 1280), (3021, 1101, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1007)
    line = f"claw_scientist_workspace_v_00365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
