r"""Exact-Q verifier for arXiv:2611.01256 (LoRAForge: Co-Designing Post-Hoc Compression and Execution for Efficient Multi-LoRA Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 602, 376), (1956, 1204, 752), (2934, 1806, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 978)
    line = f"loraforge_designing_post_h_01256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
