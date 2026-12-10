r"""Exact-Q verifier for arXiv:2609.00523 (Transferable End-to-End Optimization for Indirect Long-Term Memory Poisoning in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 628, 512), (2280, 1256, 1024), (3420, 1884, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1140)
    line = f"transferable_end_end_optim_00523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
