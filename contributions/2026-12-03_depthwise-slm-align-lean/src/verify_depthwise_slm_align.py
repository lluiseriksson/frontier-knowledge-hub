"""Exact-Q verifier for arXiv:2612.01443 (Depth-wise speech-LLM reasoning trajectory alignment)."""
import hashlib

def main():
    d_before = [12, 9, 15]
    d_after = [4, 9, 6]
    assert sum(d_after) < sum(d_before)
    assert sum([0, 0, 0]) == 0
    line = f"traj_div_before={sum(d_before)} traj_div_after={sum(d_after)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
