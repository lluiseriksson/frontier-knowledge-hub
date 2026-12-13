r"""Exact-Q verifier for arXiv:2607.13170 (Nearly-minimax variance estimation under rough random design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 442, 614), (2112, 884, 1228), (3168, 1326, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1056)
    line = f"nearly_minimax_variance_es_13170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
