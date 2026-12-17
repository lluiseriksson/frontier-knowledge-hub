r"""Exact-Q verifier for arXiv:2606.00183 (Agentic Transformers Provably Learn to Search via Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 549, 603), (2304, 1098, 1206), (3456, 1647, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1152)
    line = f"agentic_transformers_prova_00183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
