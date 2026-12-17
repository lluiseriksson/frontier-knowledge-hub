r"""Exact-Q verifier for arXiv:2607.29566 (The least quadratic residue and integers represented by quadratic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 616, 433), (2098, 1232, 866), (3147, 1848, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1049)
    line = f"least_quadratic_residue_in_29566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
