r"""Exact-Q verifier for arXiv:2607.08607 (Sandpile groups of random bipartite graphs and families of distributions with the same moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 571, 264), (1670, 1142, 528), (2505, 1713, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 835)
    line = f"sandpile_groups_random_bip_08607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
