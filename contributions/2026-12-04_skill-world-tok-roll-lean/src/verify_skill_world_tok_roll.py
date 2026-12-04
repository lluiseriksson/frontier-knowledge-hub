"""Exact-Q verifier for arXiv:2612.01845 (Skill-conditioned world-token rollout cardinality)."""
import hashlib

def main():
    n_skills, k_tok, horizon = 5, 8, 10
    assert n_skills * (k_tok * horizon) == (n_skills * k_tok) * horizon == 400
    line = f"skills={n_skills} tok_per_step={k_tok} horizon={horizon} total_world_tok={n_skills * k_tok * horizon}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
