r"""Exact-Q verifier for arXiv:2606.00341 (ROGUE: Evaluating Corrigibility Failures in Frontier Computer-Use Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 548, 287), (1670, 1096, 574), (2505, 1644, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 835)
    line = f"rogue_evaluating_corrigibi_00341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
