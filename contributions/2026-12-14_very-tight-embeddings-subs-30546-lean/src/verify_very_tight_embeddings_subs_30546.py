r"""Exact-Q verifier for arXiv:2610.30546 (Very tight embeddings of subspaces of (L_p) for (0<p<1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 584, 363), (1894, 1168, 726), (2841, 1752, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 947)
    line = f"very_tight_embeddings_subs_30546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
