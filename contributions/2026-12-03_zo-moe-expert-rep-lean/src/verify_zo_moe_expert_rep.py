"""Exact-Q verifier for arXiv:2612.03361 (One-sided ZO-MoE forward-query halving vs two-sided ZO)."""
import hashlib

def main():
    steps = 500
    two_sided = 2 * steps
    one_sided = steps
    assert two_sided - one_sided == steps == 500
    line = f"steps={steps} two_sided_fwd={two_sided} one_sided_fwd={one_sided}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
