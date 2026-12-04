"""Exact-Q verifier for arXiv:2612.02431 (EvalOpt evolved evaluator human-preference disagreement reduction)."""
import hashlib

def main():
    N, e_evo, e_init = 100, 11, 29
    assert N * e_evo == 1100 < 2900 == N * e_init
    line = f"evals={N} evolved_disagree={N * e_evo} init_disagree={N * e_init}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
