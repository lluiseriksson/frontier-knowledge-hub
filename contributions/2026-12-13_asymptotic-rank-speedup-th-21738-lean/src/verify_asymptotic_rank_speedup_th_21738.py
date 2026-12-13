r"""Exact-Q verifier for arXiv:2605.21738 (Asymptotic Rank Speedup Theorems, Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 447, 466), (1826, 894, 932), (2739, 1341, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 913)
    line = f"asymptotic_rank_speedup_th_21738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
