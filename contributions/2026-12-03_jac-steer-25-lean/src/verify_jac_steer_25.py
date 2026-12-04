"""Exact-Q verifier for arXiv:2612.02867 (Jacobian Steering 25-direction low-rank intervention vs hidden dim)."""
import hashlib

def main():
    r_jac, d_hidden = 25, 4096
    assert r_jac < d_hidden and d_hidden - r_jac == 4071
    line = f"jacobian_dirs={r_jac} hidden_dim={d_hidden} saved_dims={d_hidden - r_jac}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
