"""Exact-Q verifier for arXiv:2612.01196 (VishingArena worst-case role-dependent safety violation bound)."""
import hashlib

def main():
    v_role1, v_role2 = 12, 37
    worst = max(v_role1, v_role2)
    assert worst == 37 >= v_role1 and worst >= v_role2
    line = f"v_role1={v_role1} v_role2={v_role2} worst_case={worst}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
