"""Exact-Q verifier for arXiv:2612.03647 (European defence procurement fragmentation fixed-cost overhead)."""
import hashlib

def main():
    n_variants, fixed_cost = 17, 50
    frag_cost = n_variants * fixed_cost
    joint_cost = fixed_cost
    savings = frag_cost - joint_cost
    assert savings == (n_variants - 1) * fixed_cost == 800
    line = f"variants={n_variants} frag={frag_cost} joint={joint_cost} savings={savings}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
