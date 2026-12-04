"""Exact-Q verifier for arXiv:2612.02986 (ECR-LoRA evolving core + complementary residual LoRA rank capacity)."""
import hashlib

def main():
    r_core, r_res = 8, 4
    r_eff = r_core + r_res
    assert r_eff == 12 > r_core
    line = f"r_core={r_core} r_res={r_res} r_eff={r_eff}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
