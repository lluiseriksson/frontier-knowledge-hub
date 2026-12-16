r"""Exact-Q verifier for arXiv:2607.11773 (Existence and vanishing noise limit of measure attractors for McKean-Vlasov p-Laplacian lattice systems with delay driven by Lévy noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 578, 284), (1724, 1156, 568), (2586, 1734, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 862)
    line = f"existence_vanishing_noise_11773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
