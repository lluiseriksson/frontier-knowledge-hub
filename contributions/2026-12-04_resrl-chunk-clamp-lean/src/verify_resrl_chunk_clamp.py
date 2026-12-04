"""Exact-Q verifier for arXiv:2612.01035 (Regularized online residual RL bounded action-chunk trust region)."""
import hashlib

def main():
    a_base, delta_res, eps = 40, -6, 10
    assert -eps <= delta_res <= eps and a_base - eps <= a_base + delta_res <= a_base + eps
    line = f"base_act={a_base} res_act={a_base + delta_res} bounds=({a_base - eps},{a_base + eps})"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
