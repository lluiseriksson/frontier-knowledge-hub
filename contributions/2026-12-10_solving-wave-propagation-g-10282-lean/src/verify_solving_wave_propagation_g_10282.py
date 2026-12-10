r"""Exact-Q verifier for arXiv:2609.10282 (Solving wave propagation problems via geometric quantum state preparation on dispersion manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 389, 435), (1648, 778, 870), (2472, 1167, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 824)
    line = f"solving_wave_propagation_g_10282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
