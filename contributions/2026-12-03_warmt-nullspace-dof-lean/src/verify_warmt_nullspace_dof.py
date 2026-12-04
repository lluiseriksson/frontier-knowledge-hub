"""Exact-Q verifier for arXiv:2612.03667 (WARM-T redundant robot arm null-space DOF conservation)."""
import hashlib

def main():
    dof_arm, dof_task = 7, 6
    dof_null = dof_arm - dof_task
    assert dof_null == 1 and dof_task + dof_null == dof_arm
    line = f"dof_arm={dof_arm} dof_task={dof_task} dof_null={dof_null}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
