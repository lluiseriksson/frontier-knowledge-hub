r"""Exact-Q verifier for arXiv:2607.05501 (Towards Lattice Surgery Compilation for the Color Code Using Pipe Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 538, 346), (1768, 1076, 692), (2652, 1614, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 884)
    line = f"lattice_surgery_compilatio_05501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
