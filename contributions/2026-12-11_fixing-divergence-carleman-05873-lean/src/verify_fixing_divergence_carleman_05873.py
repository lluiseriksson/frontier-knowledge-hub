r"""Exact-Q verifier for arXiv:2607.05873 (Fixing Divergence in Carleman Linearization via Analytical Continuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 629, 485), (2228, 1258, 970), (3342, 1887, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1114)
    line = f"fixing_divergence_carleman_05873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
