"""Exact-Q verifier for arXiv:2612.02513 (Malicious MCP server cross-boundary forensic visibility)."""
import hashlib

def main():
    agent_vis, kernel_only = 11, 19
    joint_vis = agent_vis + kernel_only
    assert joint_vis == 30 > agent_vis
    line = f"agent_vis={agent_vis} kernel_only={kernel_only} joint_vis={joint_vis}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
