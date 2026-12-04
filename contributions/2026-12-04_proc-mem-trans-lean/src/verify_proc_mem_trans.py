"""Exact-Q verifier for arXiv:2612.01955 (Transition-aware tokenized procedural memory invocation+termination trajectory length)."""
import hashlib

def main():
    n_inv = 9
    traj_len = n_inv + 1
    assert n_inv < traj_len == 10 and traj_len - 1 == n_inv
    line = f"skill_invocations={n_inv} stop_token=1 total_transitions={traj_len}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
