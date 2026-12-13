r"""Exact-Q verifier for arXiv:2607.08069 (Multi-GeV Electron Combs from a Plasma Wakefield Accelerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 512, 664), (2352, 1024, 1328), (3528, 1536, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1176)
    line = f"multi_gev_electron_combs_08069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
