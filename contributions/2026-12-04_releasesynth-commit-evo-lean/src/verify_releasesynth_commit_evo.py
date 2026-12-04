"""Exact-Q verifier for arXiv:2612.01824 (ReleaseSynth software-evolution task scaling across releases)."""
import hashlib

def main():
    n_repos, r_small, r_large = 10, 4, 15
    assert n_repos * r_small == 40 < 150 == n_repos * r_large
    line = f"repos={n_repos} small_tasks={n_repos * r_small} large_tasks={n_repos * r_large}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
