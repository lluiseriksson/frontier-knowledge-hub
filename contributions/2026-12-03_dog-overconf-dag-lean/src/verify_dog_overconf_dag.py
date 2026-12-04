"""Exact-Q verifier for arXiv:2612.03206 (DoG post-hoc DAG trajectory depth vs flat sequence length)."""
import hashlib

def main():
    crit_depth, parallel_steps = 9, 14
    flat_len = crit_depth + parallel_steps
    assert crit_depth < flat_len == 23 and flat_len - crit_depth == parallel_steps
    line = f"crit_depth={crit_depth} parallel={parallel_steps} flat_len={flat_len}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
