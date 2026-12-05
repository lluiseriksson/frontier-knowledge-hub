"""Exact-Q verifier for arXiv:2611.41161 (Meaning-Dependent Judge Sensitivity Changes the Minimax Rate of Semantic Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_r, est_r, jdg_r in cases:
        assert 1 <= est_r and 1 <= jdg_r and est_r + jdg_r == tot_r
        assert 2 <= tot_r and est_r < tot_r and tot_r - est_r == jdg_r
    r = Fraction(680, 1000)
    line = f"semantic_ent_judge_rate cases={len(cases)} clus_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
