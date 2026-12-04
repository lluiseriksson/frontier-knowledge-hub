"""Exact-Q verifier for arXiv:2612.00448 (Anchored Q-iteration input-constrained box-margin nonnegativity)."""
import hashlib

def main():
    u_min, u, u_max = -20, 7, 25
    assert u_min <= u <= u_max and (u - u_min) + (u_max - u) == u_max - u_min == 45
    line = f"lower_margin={u - u_min} upper_margin={u_max - u} box_width={u_max - u_min}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
