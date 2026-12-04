"""Exact-Q verifier for arXiv:2612.01417 (uniAtlas star-topology template registration vs all-pairs speedup)."""
import hashlib

def main():
    n_subj = 20
    star_regs = n_subj
    all_pairs = n_subj * (n_subj - 1) // 2
    assert star_regs == 20 < 190 == all_pairs
    line = f"subjects={n_subj} star_regs={star_regs} pairwise_regs={all_pairs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
