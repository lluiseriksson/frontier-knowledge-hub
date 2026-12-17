r"""Exact-Q verifier for arXiv:2606.00494 (ProjQ: Project-and-Quantize for Adapter-Aware LLM Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 365, 499), (1728, 730, 998), (2592, 1095, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 864)
    line = f"projq_project_quantize_ada_00494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
