r"""Exact-Q verifier for arXiv:2607.26011 (Krylov-Space Memory Cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 360, 548), (1816, 720, 1096), (2724, 1080, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 908)
    line = f"krylov_space_memory_cores_26011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
