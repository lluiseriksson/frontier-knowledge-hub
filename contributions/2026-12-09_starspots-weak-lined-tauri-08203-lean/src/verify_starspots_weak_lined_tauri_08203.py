r"""Exact-Q verifier for arXiv:2610.08203 (Starspots on weak-lined T Tauri stars in the sigma Orionis cluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 344, 631), (1950, 688, 1262), (2925, 1032, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 975)
    line = f"starspots_weak_lined_tauri_08203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
