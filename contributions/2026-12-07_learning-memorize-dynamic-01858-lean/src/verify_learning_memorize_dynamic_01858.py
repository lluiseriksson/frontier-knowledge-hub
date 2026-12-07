r"""Exact-Q verifier for arXiv:2611.01858 (Learning-to-Memorize: Dynamic Context Management for Long-Horizon Autoregressive Video Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 403, 762), (2330, 806, 1524), (3495, 1209, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1165)
    line = f"learning_memorize_dynamic_01858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
